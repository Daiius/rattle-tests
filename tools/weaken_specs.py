#!/usr/bin/env python3
"""約束（specs）を 1 か所ずつ間違えさせ、約束だけを試す補題（`proofs/Meaning.antt`・`proofs/Privacy.antt`・`proofs/Guarantee.antt`・`lemmas/`）が気付くかを見る。

コードではなく仕様のほうを変えるので、「約束のどこが、どの補題にも守られていないか」が分かる。変え方は 2 通り。
  条件  条件を 1 つずつ外す
  値    文字列の最後の 1 文字を変える、数を 1 増やす、`<` と `≤` や `true` と `false` を取り替える、`cond` の 2 つの枝を入れ替える。
        約束とコードが同じように間違っていれば、証明はそのまま通るので、気付けるのは補題だけである
試し検査（`.dev`）だけを 4 件ずつ並べて動かす。気付かなかった所を最後に並べる。それが直ちに誤りとは限らない。
  tools/weaken_specs.py                    全部の crate
  tools/weaken_specs.py web epoll          その crate だけ
  tools/weaken_specs.py web_file -- Reads  名前にその語を含むものだけ
"""
import concurrent.futures
import os
import pathlib
import queue
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
AT_ONCE = 4
# crate: (フォルダー, 変える file, 小さな関数)。コードの証明はその関数だけにする。補題の module は、どれを選んでも全部検査される
CRATES = {
    "answers": ("httpd/parts/answers", ["Pages", "Paths"], "same"),
    "asks": ("httpd/parts/asks", ["Lib"], "reads"),
    "clock": ("httpd/parts/clock", ["Lib"], "is_late"),
    "dates": ("httpd/parts/dates", ["Calendar", "Spelling", "Reading", "Stamping"], "same"),
    "epoll": ("httpd/servers/epoll", ["Server"], "is_queued"),
    "files": ("httpd/parts/files", ["Pages", "Ranges", "Tags"], "is_file_byte"),
    "keys": ("httpd/parts/keys", ["Lib"], "cut"),
    "logins": ("httpd/parts/logins", ["Lib"], "is_from_here"),
    "notes": ("httpd/parts/notes", ["Lib"], "copied"),
    "replies": ("httpd/parts/replies", ["Lib"], "add"),
    "request": ("httpd/parts/request", ["Grammar", "Chunked", "Headers", "Fields", "Text", "Parse", "Walk", "Tags", "Ranges", "Dates", "Bearer", "Body"], "is_blank"),
    "sessions": ("httpd/parts/sessions", ["Lib"], "impl-Sessions-new"),
    "web": ("runtime/servers/web", ["Talking"], "may_stay"),
    "web_file": ("httpd/servers/web_file", ["Rules", "Notes"], "is_nothing_yet"),
}
# `request` では、文法（`Grammar`・`Chunked`）と計算方法（`Parse`・`Walk`）が食い違わないことを `lemmas/` が見る。
# しかし、両方が使う定義の間違いは、たまたま証明の書き方に引っかかったときしか `lemmas/` では落ちない。
# そこで、文法だけが使う定義のほかは、証明を空にして、具体例（`proofs/Guarantee.antt`）だけで試す
EXAMPLES = {"request": "Guarantee", "dates": "Meaning"}
ONLY_GRAMMAR = {"Grammar", "Chunked"}
SHARED = {"digit", "is_method_byte", "is_visible", "is_method", "is_target", "is_absolute", "names_host", "ends_host"}
# 値を変えない定義。`socket` の引数など Linux に渡す番号で、補題にしても同じ数を書き写すだけになる。
# 正しいかどうかは、動かす試験（`try*.sh`）で見る。`SOCK_CLOEXEC` のように、動きに現れにくいものは残る
FOR_LINUX = {("web_file", "IsSetup"), ("web_file", "accept_flags"), ("web_file", "IsNext.creates")}
# 変えても意味が同じになる所
SAME = [
    ("answers", "no_tag:", "«0»"),  # 1 もヘッダーの値に書けない文字
    ("web_file", "address:", "«18085» /"),  # 18086 / 256 も同じ
    ("web_file", "address:", "/ «256»"),  # 18085 / 257 も同じ
    ("web_file", "tag_for:", "«64»"),  # 印に使うのは下位 64 bit だけ
    ("request", "target_path:", "drop «7»"),  # host は 1 文字以上なので、1 文字余分に除いても同じ
    ("request", "is_host_byte:", "«90»"),  # 91 の `[` は、もともと使える文字
    ("request", "is_host_byte:", "«57»"),  # 58 の `:` も同じ
    ("request", "Fits:", ""),  # 数があふれないための `requires` で、外へ見せる約束には出てこない
    ("dates", "day_in:", "«8029»"),  # 9999 年までしか扱わないので、それより先まで探しても同じ
    ("dates", "day_in:", "«11»"),  # 12 月より先には進まない
    ("dates", "at:", "«0»"),  # 長さを確かめてから使う
    ("dates", "month_of:", "«12»"),  # 13 番目の名前は空で、3 文字の名前とは一致しない
    ("dates", "fixed:", "«9999»"),  # 4 桁の数は 9999 まで
    ("dates", "fixed:", "«ltb» (claimed"),  # `end_of_time` は 10000 年
    ("dates", "from_850:", "% «100»"),  # 上の 2 桁は 99 まで
    ("dates", "first_size:", "«0»"),  # LF がなければ、全体の後ろに入るのは同じ
    ("web", "IsYoung: ⊤", ""),  # `⊤` と `Unit {0}`
]


def pieces(text, marks="→"):
    """いちばん外側の `marks` で区切る。"""
    out, depth, start = [], 0, 0
    for at, letter in enumerate(text):
        depth += (letter in "([{") - (letter in ")]}")
        if letter in marks and depth == 0:
            out.append((start, at))
            start = at + 1
    return out + [(start, len(text))]


def is_binder(part):
    """`(x : A)` のような変数か。証明を持つ組は条件として数える。"""
    return re.fullmatch(r"(\s*[({][\w ]+ : [^()]*(\([^()]*\))?[^()]*[)}])+\s*", part) and not re.search("[≡×⊎<≤⊥]", part)


def trimmed(text, start, end):
    part = text[start:end]
    return start + len(part) - len(part.lstrip()), end - len(part) + len(part.rstrip())


def parts_of(text, start, end):
    """`A × (B ⊎ C)` の A・B・C。区切れなければ、それ自身。"""
    start, end = trimmed(text, start, end)
    parts = pieces(text[start:end], "×⊎")
    if len(parts) > 1 and len(pieces(text[start:end])) == 1:
        for low, high in parts:
            yield from parts_of(text, start + low, start + high)
    elif text[start] == "(" and text[end - 1] == ")" and not is_binder(text[start:end]) \
            and all(high < end - start for _, high in pieces(text[start:end], ")")[:-1]) and "×" in text[start:end]:
        yield from parts_of(text, start + 1, end - 1)
    elif not is_binder(text[start:end]):
        yield start, end


def conditions(text):
    """(名前, 始まり, 終わり)。規則の引数、record の field、`Type 0` を返す定義の本体の、それぞれの条件。"""
    # 注釈の中の記号で区切らないよう、同じ長さの空白にしてから読む
    text = re.sub(r"--.*", lambda it: " " * len(it[0]), text)

    def named(where, start, end):
        return f"{where}: {' '.join(text[start:end].split())}", start, end

    for data in re.finditer(r"^( *)pub data (\w+)[^\n]*(?:\n(?!\1  \w+ :)[^\n]+)*?where\n((?:\1  .*\n|\n)+)", text, re.M):
        for it in re.finditer(r"^%s  (\w+) :((?:[^\n]*\n)(?:%s    [^\n]*\n)*)" % (data[1], data[1]), data[3], re.M):
            base = data.start(3) + it.start(2)
            for low, high in pieces(it[2])[:-1]:
                if not is_binder(it[2][low:high]):
                    yield named(f"{data[2]}.{it[1]}", *trimmed(text, base + low, base + high))
    for record in re.finditer(r"^pub record (\w+)[^\n]*where\n((?:  .*\n|\n)+)", text, re.M):
        for it in re.finditer(r"^  pub (\w+) :(.*)$", record[2], re.M):
            if re.search(r"[≡×⊎<≤⊥]| [A-Z]\w+ \w", it[2]) and not re.fullmatch(r" *List \w+", it[2]):
                yield named(f"{record[1]}.{it[1]}", *trimmed(text, record.start(2) + it.start(2), record.start(2) + it.end(2)))
    for it in re.finditer(r"^abbrev pub (\w+) :[^\n]*→ Type 0\n", text, re.M):
        for line in re.finditer(r"^%s [^=\n]*=((?:[^\n]*\n)(?:  +\S[^\n]*\n| +\n)*)" % it[1], text, re.M):
            for start, end in parts_of(text, line.start(1), line.end(1)):
                if text[start:end] not in ("Unit {0}", "⊥"):
                    yield named(it[1], start, end)


def atoms(text, start):
    """`start` から後ろに並ぶ、関数の引数（語か、括弧で囲んだ全体）の場所。"""
    at = start
    while found := re.compile(r"\s*([\w«»'.]+|(?=[(\[]))").match(text, at):
        low = at = found.start(1)
        if found[1]:
            at = found.end()
        else:
            depth = 0
            while True:
                depth += (text[at] in "([{") - (text[at] in ")]}")
                at += 1
                if depth == 0:
                    break
        yield low, at


def values(text):
    """(名前, 始まり, 終わり, 代わりの文字列)。定義の中の値を 1 か所ずつ変える。"""
    whole = text
    # 文字列は、最後の 1 文字を変える
    strings = re.sub(r"--.*|^(?:pub )?from .*(?:\n  .*)*", blank_lines, text, flags=re.M)
    # ほかの値を探すときは、注釈・文字列・import・universe の数を見ない
    text = re.sub(r"--.*|\"[^\"\n]*\"|^(?:pub )?from .*(?:\n  .*)*|\bType \d+|\{\d+\}", blank_lines, text, flags=re.M)
    heads = [(it.start(), it[1]) for it in re.finditer(r"^ *(?:pub data|pub record|abbrev pub|pub) (\w+)|^ +(?:pub )?(\w+) :", text, re.M) if it[1]]
    rules = [(it.start(), it[1]) for it in re.finditer(r"^ +(?:pub )?(\w+) :", text, re.M)]

    def found(start, end, new):
        owner = max((it for it in heads if it[0] <= start), default=(0, "?"))
        rule = max((it for it in rules if owner[0] < it[0] <= start), default=None)
        line = whole[whole.rfind("\n", 0, start) + 1:start] + "«" + whole[start:end] + "»" + whole[end:].split("\n")[0]
        return f"{owner[1]}{'.' + rule[1] if rule else ''}: {' '.join(line.split())} → {' '.join(new.split())}", start, end, new

    for it in re.finditer(r"\"[^\"\n]+\"", strings):
        yield found(*it.span(), it[0][:-2] + ("y" if it[0][-2] == "x" else "x") + '"')
    for it in re.finditer(r"(?<![\w.«])(0x[0-9a-f]+|\d+)(?![\w»])", text):
        yield found(*it.span(), str(int(it[0], 0) + 1))
    for it in re.finditer(r"(?<=\s)[<≤](?=\s)|(?<![\w.])(?:true|false|leb|ltb)(?!\w)", text):
        yield found(*it.span(), {"<": "≤", "≤": "<", "leb": "ltb", "ltb": "leb", "true": "false", "false": "true"}[it[0]])
    for it in re.finditer(r"(?<![\w.])cond(?=\s)", text):
        parts = list(atoms(text, it.end()))
        if len(parts) >= 3:
            (_, _), (low, middle), (last, high) = parts[:3]
            yield found(low, high, text[last:high] + text[middle:last] + text[low:middle])


def blank_lines(it):
    return re.sub(r"[^\n]", " ", it[0])


def by_examples(crate, name, title):
    """具体例だけで試すか。"""
    return crate in EXAMPLES and (name not in ONLY_GRAMMAR or re.split("[.:]", title)[0] in SHARED)


def keep_examples(crate, tree):
    """具体例のほかの証明を空にする。どれかが落ちると、それを使う module は検査されないため。"""
    where = tree / CRATES[crate][0]
    kept = EXAMPLES[crate]
    others = [it for it in (where / "proofs").rglob("*.antt") if it.stem not in ("Lib", kept)]
    header = "from RattleGenerated.Prelude use ThisTarget\nmod proofs ⦃this_target : ThisTarget⦄ where\n\n"
    names = [it.stem for it in others if it.stem != "Invariants" and it.parent == where / "proofs"]
    texts = {it: "\n" for it in [*others, *(where / "lemmas").rglob("*.antt")]}
    texts[where / "proofs/Lib.antt"] = header + "".join(f"mod {it}\n" for it in [kept, *names])
    for path, text in texts.items():
        path.unlink()
        path.write_text(text)


def trial(folder, crate, rules, text, alone):
    """仕様の file を `text` にして試し検査を 1 回。(通ったか, 補題が落ちたか, log)"""
    where, _, function = CRATES[crate]
    (folder / "tree/_main" / rules).write_text(text)
    ran = subprocess.run([str(ROOT / f"bazel-bin/{where}/{crate}.dev"), "--only", function], cwd=folder / "tree/_main",
                         env={**os.environ, "RATTLE_DEV_STATE": str(folder / "state")}, capture_output=True, text=True)
    log = ran.stdout + ran.stderr
    if alone:
        # コードの証明は空にしたので、終了コードでは分からない
        noticed = bool(re.search(rf"proofs/{EXAMPLES[crate]}\.antt:\d+", log))
        return bool(re.search(r"^found \d+ error", log, re.M)) and not re.search(r"\.antt:\d+", log), noticed, log
    return ran.returncode == 0, bool(re.search(r"(proofs/(?:Meaning|Privacy)|lemmas/\w+)\.antt:\d+", log)), log


def changes_of(crate, whole):
    """(名前, 始まり, 終わり, 代わりの文字列の候補)"""
    # 引数を省いて書いた定義では、`Unit {0}` は型が合わない。そのときは関数にする
    found = [(*it, ("Unit {0}", "(λ _. Unit {0})")) for it in conditions(whole)]
    found += [(*it[:3], it[3:]) for it in values(whole) if not {(crate, re.split("[.:]", it[0])[0]), (crate, it[0].split(":")[0])} & FOR_LINUX]
    return [it for it in found if not any((crate, it[0][:len(name)]) == (of, name) and place in it[0] for of, name, place in SAME)]


def look(crate, name, words, made, alone=False):
    """1 つの file の約束を順に変える。気付かなかったものの数を返す。"""
    where = CRATES[crate][0]
    rules = f"{where}/specs/{name}.antt"
    whole = (ROOT / rules).read_text()
    asked = [it for it in changes_of(crate, whole) if by_examples(crate, name, it[0]) == alone and (not words or any(word in it[0] for word in words))]
    if not asked:
        return 0
    free = queue.Queue()
    for number in range(AT_ONCE):
        folder = pathlib.Path(made) / f"{crate}-{name}-{alone}-{number}"
        # symlink の木を写し、変える 1 file だけを実体にする。リポジトリの file には触れない
        shutil.copytree(ROOT / f"bazel-bin/{where}/{crate}.dev.runfiles", folder / "tree", symlinks=True)
        (folder / "tree/_main" / rules).unlink()
        if alone:
            keep_examples(crate, folder / "tree/_main")
        free.put(folder)

    def weaken(it):
        title, start, end, instead = it
        folder = free.get()
        try:
            for new in instead:
                passed, noticed, log = trial(folder, crate, rules, whole[:start] + new + whole[end:], alone)
                if f"specs/{name}.antt:" not in log:
                    return title, passed, noticed, log
            return title, None, False, log
        finally:
            free.put(folder)

    first = free.get()
    passed, _, log = trial(first, crate, rules, whole, alone)
    free.put(first)
    if not passed:
        sys.exit(f"変える前の {crate} が通らない:\n" + log[-1500:])
    missed, needed = [], []
    with concurrent.futures.ThreadPoolExecutor(AT_ONCE) as pool:
        for title, passed, noticed, log in pool.map(weaken, asked):
            if passed is None:
                needed.append(title)
            elif not noticed:
                if not passed and not re.search(r"^found \d+ error", log, re.M):
                    sys.exit(f"検査が途中で止まった: {title}\n{log[-1500:]}")
                missed.append(title)
    print(f"{crate} の {name}{'（具体例だけ）' if alone else ''}: {len(asked)} か所のうち、補題が気付かなかったもの {len(missed)}、仕様の型が合わず変えられないもの {len(needed)}", flush=True)
    for title in missed:
        print(f"  {title}", flush=True)
    return len(missed)


def main():
    asked, words = sys.argv[1:], []
    if "--" in asked:
        asked, words = asked[:asked.index("--")], asked[asked.index("--") + 1:]
    if unknown := [it for it in asked if it not in CRATES]:
        sys.exit(f"知らない crate: {' '.join(unknown)}（あるのは {' '.join(CRATES)}）")
    asked = asked or list(CRATES)
    built = subprocess.run([ROOT / "tools/bazel.sh", "build", *(f"//{CRATES[it][0]}:{it}.dev" for it in asked)], capture_output=True, text=True)
    if built.returncode:
        sys.exit(built.stderr[-1500:])
    with tempfile.TemporaryDirectory() as made:
        sys.exit(1 if sum(look(it, name, words, made, alone) for it in asked for name in CRATES[it][1] for alone in (False, True)) else 0)


main()
