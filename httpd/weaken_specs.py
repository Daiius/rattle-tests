#!/usr/bin/env python3
"""約束（specs）の条件を 1 つずつ外し、`proofs/Meaning.antt` の補題が気付くかを見る。

コードではなく仕様を弱めるので、「どの条件が、どの補題にも守られていないか」が分かる。試し検査（`.dev`）だけを
4 件ずつ並べて動かす。補題が落ちなかった条件を最後に並べる。それが直ちに誤りとは限らない。
  httpd/weaken_specs.py epoll                 全部
  httpd/weaken_specs.py web_file heard Reads  名前にその語を含むものだけ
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
if sys.argv[1:2] == [] or sys.argv[1] not in CRATES:
    sys.exit(f"使い方: weaken_specs.py {'|'.join(CRATES)} [語…]")
CRATE, WORDS = sys.argv[1], sys.argv[2:]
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
    asked = [it for it in conditions(whole) if not WORDS or any(word in it[0] for word in WORDS)]
    with tempfile.TemporaryDirectory() as made:
        free = queue.Queue()
        for number in range(AT_ONCE):
            folder = pathlib.Path(made) / str(number)
            # symlink の木を写し、変える 1 file だけを実体にする。リポジトリの file には触れない
            shutil.copytree(f"{SCRIPT}.runfiles", folder / "tree", symlinks=True)
            (folder / "tree/_main" / RULES).unlink()
            free.put(folder)

        def weaken(it):
            name, start, end = it
            folder = free.get()
            try:
                # 引数を省いて書いた定義では、`Unit {0}` は型が合わない。そのときは関数にする
                for nothing in ("Unit {0}", "(λ _. Unit {0})"):
                    passed, lines, log = trial(folder, whole[:start] + nothing + whole[end:])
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
    print("\n".join(missed))
    if needed:
        print("仕様のほかの部分が使っていて、外せないもの: " + "、".join(needed))
    print(f"{len(asked)} 個のうち、補題が気付かなかったもの {len(missed)} 個")


main()
