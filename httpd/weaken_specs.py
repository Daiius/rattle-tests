#!/usr/bin/env python3
"""約束（specs）の条件を 1 つずつ外し、`proofs/Meaning.antt` の補題が気付くかを見る。

コードではなく仕様を弱めるので、「どの条件が、どの補題にも守られていないか」が分かる。試し検査（`.dev`）だけを
4 件ずつ並べて動かす。補題が落ちなかった条件を最後に並べる。それが直ちに誤りとは限らない。
  httpd/weaken_specs.py epoll                 全部
  httpd/weaken_specs.py web_file heard Reads  名前にその語を含むものだけ
  httpd/weaken_specs.py --values web_file     条件を外す代わりに、値を 1 か所ずつ変える（数を 1 増やす、`<` と `≤`、
                                              `true` と `false`、`cond` の 2 つの枝）。約束とコードが同じように間違っていれば、
                                              証明はそのまま通る。それに補題が気付くかを見る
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
# crate: (弱める file, 小さな関数)。コードの証明はその関数だけにする。補題の module は、どれを選んでも全部検査される
CRATES = {"web_file": ("Rules", "has_passed"), "epoll": ("Server", "is_queued")}
# `--values` で変えない定義。`socket` の引数など Linux に渡す番号で、補題にしても同じ数を書き写すだけになる。
# 正しいかどうかは、動かす試験（`try*.sh`）で見る。`SOCK_CLOEXEC` のように、動きに現れにくいものは残る
FOR_LINUX = {"IsSetup", "accept_flags"}
# 変えても意味が同じになる所（18085 / 256 と 18086 / 256 は同じ。印に使うのは下位 64 bit だけなので、65 でも同じ）
SAME = [("address:", "«18085» /"), ("address:", "/ «256»"), ("tag_for:", "«64»")]
VALUES = "--values" in sys.argv[1:2]
ARGUMENTS = sys.argv[1 + VALUES:]
if ARGUMENTS[:1] == [] or ARGUMENTS[0] not in CRATES:
    sys.exit(f"使い方: weaken_specs.py [--values] {'|'.join(CRATES)} [語…]")
CRATE, WORDS = ARGUMENTS[0], ARGUMENTS[1:]
RULES, FUNCTION = f"httpd/servers/{CRATE}/specs/{CRATES[CRATE][0]}.antt", CRATES[CRATE][1]
SCRIPT = ROOT / f"bazel-bin/httpd/servers/{CRATE}/{CRATE}.dev"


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
    # 注釈・文字列・import・universe の数は変えない
    whole = text
    text = re.sub(r"--.*|\"[^\"\n]*\"|^(?:pub )?from .*(?:\n  .*)*|\bType \d+|\{\d+\}", blank_lines, text, flags=re.M)
    heads = [(it.start(), it[1]) for it in re.finditer(r"^ *(?:pub data|pub record|abbrev pub|pub) (\w+)|^ +(?:pub )?(\w+) :", text, re.M) if it[1]]
    rules = [(it.start(), it[1]) for it in re.finditer(r"^ +(?:pub )?(\w+) :", text, re.M)]

    def found(start, end, new):
        owner = max((it for it in heads if it[0] <= start), default=(0, "?"))
        rule = max((it for it in rules if owner[0] < it[0] <= start), default=None)
        line = whole[whole.rfind("\n", 0, start) + 1:start] + "«" + whole[start:end] + "»" + whole[end:].split("\n")[0]
        return f"{owner[1]}{'.' + rule[1] if rule else ''}: {' '.join(line.split())} → {' '.join(new.split())}", start, end, new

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


def trial(folder, text):
    """`Rules.antt` を `text` にして試し検査を 1 回。(通ったか, 補題の error の行, log)"""
    (folder / "tree/_main" / RULES).write_text(text)
    ran = subprocess.run([str(SCRIPT), "--only", FUNCTION], cwd=folder / "tree/_main", env={**os.environ, "RATTLE_DEV_STATE": str(folder / "state")},
                         capture_output=True, text=True)
    log = ran.stdout + ran.stderr
    return ran.returncode == 0, re.findall(r"proofs/Meaning\.antt:(\d+)", log), log


def main():
    built = subprocess.run([ROOT / "tools/bazel.sh", "build", f"//httpd/servers/{CRATE}:{CRATE}.dev"], capture_output=True, text=True)
    if built.returncode:
        sys.exit(built.stderr[-1500:])
    whole = (ROOT / RULES).read_text()
    # 引数を省いて書いた定義では、`Unit {0}` は型が合わない。そのときは関数にする
    changes = [(*it[:3], it[3:]) for it in values(whole)] if VALUES else \
        [(*it, ("Unit {0}", "(λ _. Unit {0})")) for it in conditions(whole)]
    if VALUES:
        kept = [it for it in changes if re.split("[.:]", it[0])[0] not in FOR_LINUX
                and not any(it[0].startswith(name) and place in it[0] for name, place in SAME)]
        print(f"Linux に渡す番号か、変えても意味が同じなので、調べないもの {len(changes) - len(kept)} 個")
        changes = kept
    asked = [it for it in changes if not WORDS or any(word in it[0] for word in WORDS)]
    with tempfile.TemporaryDirectory() as made:
        free = queue.Queue()
        for number in range(AT_ONCE):
            folder = pathlib.Path(made) / str(number)
            # symlink の木を写し、変える 1 file だけを実体にする。リポジトリの file には触れない
            shutil.copytree(f"{SCRIPT}.runfiles", folder / "tree", symlinks=True)
            (folder / "tree/_main" / RULES).unlink()
            free.put(folder)

        def weaken(it):
            name, start, end, instead = it
            folder = free.get()
            try:
                for new in instead:
                    passed, lines, log = trial(folder, whole[:start] + new + whole[end:])
                    if f"specs/{pathlib.Path(RULES).name}:" not in log:
                        return name, passed, lines, log
                return name, None, [], log
            finally:
                free.put(folder)

        first = free.get()
        passed, _, log = trial(first, whole)
        free.put(first)
        if not passed:
            sys.exit("弱める前の版が通らない:\n" + log[-1500:])
        missed, needed = [], []
        with concurrent.futures.ThreadPoolExecutor(AT_ONCE) as pool:
            for name, passed, lines, log in pool.map(weaken, asked):
                if passed is None:
                    needed.append(name)
                elif not lines:
                    if not passed and not re.search(r"^found \d+ error", log, re.M):
                        sys.exit(f"検査が途中で止まった: {name}\n{log[-1500:]}")
                    missed.append(name)
    for name in missed:
        print(name)
    if needed:
        print(f"仕様のほかの部分が使っていて、変えられないもの {len(needed)} 個: " + "、".join(needed))
    print(f"{len(asked)} 個のうち、補題が気付かなかったもの {len(missed)} 個")


main()
