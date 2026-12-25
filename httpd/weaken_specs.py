#!/usr/bin/env python3
"""web_file の約束の条件を 1 つずつ外し、`proofs/Meaning.antt` の補題が気付くかを見る。

コードではなく仕様を弱めるので、「どの条件が、どの補題にも守られていないか」が分かる。試し検査（`.dev`）だけを
4 件ずつ並べて動かす。補題が落ちなかった条件を最後に並べる。それが直ちに誤りとは限らない。
  httpd/weaken_specs.py          全部        httpd/weaken_specs.py heard Between   名前にその語を含むものだけ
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
RULES = "httpd/servers/web_file/specs/Rules.antt"
SCRIPT = ROOT / "bazel-bin/httpd/servers/web_file/web_file.dev"
AT_ONCE = 4
# コードの証明は、小さなこの関数だけにする。補題の module は、どれを選んでも全部検査される
FUNCTION = "has_passed"


def pieces(text):
    """型を、いちばん外側の `→` で区切る。"""
    out, depth, start = [], 0, 0
    for at, letter in enumerate(text):
        depth += (letter in "([{") - (letter in ")]}")
        if letter == "→" and depth == 0:
            out.append((start, at))
            start = at + 1
    return out + [(start, len(text))]


def conditions(text):
    """(名前, 始まり, 終わり)。constructor の引数のうち、`(x : A)` のような変数ではないもの。"""
    for data in re.finditer(r"^( *)pub data (\w+)[^\n]*(?:\n(?!\1  \w+ :)[^\n]+)*?where\n((?:\1  .*\n|\n)+)", text, re.M):
        for it in re.finditer(r"^%s  (\w+) :((?:[^\n]*\n)(?:%s    [^\n]*\n)*)" % (data[1], data[1]), data[3], re.M):
            base = data.start(3) + it.start(2)
            for start, end in pieces(it[2])[:-1]:
                part = it[2][start:end]
                if re.fullmatch(r"(\s*\([\w ]+ : [^()]*(\([^()]*\))?[^()]*\))+\s*", part) and "≡" not in part and "×" not in part:
                    continue
                left = len(part) - len(part.lstrip())
                body = part.strip()
                yield f"{data[2]}.{it[1]}: {' '.join(body.split())}", base + start + left, base + start + left + len(body)


def trial(folder, text):
    """`Rules.antt` を `text` にして試し検査を 1 回。(通ったか, 補題の error の行, log)"""
    (folder / "tree/_main" / RULES).write_text(text)
    ran = subprocess.run([str(SCRIPT), "--only", FUNCTION], cwd=folder / "tree/_main", env={**os.environ, "RATTLE_DEV_STATE": str(folder / "state")},
                         capture_output=True, text=True)
    log = ran.stdout + ran.stderr
    return ran.returncode == 0, re.findall(r"proofs/Meaning\.antt:(\d+)", log), log


def main():
    built = subprocess.run([ROOT / "tools/bazel.sh", "build", "//httpd/servers/web_file:web_file.dev"], capture_output=True, text=True)
    if built.returncode:
        sys.exit(built.stderr[-1500:])
    whole = (ROOT / RULES).read_text()
    asked = [it for it in conditions(whole) if not sys.argv[1:] or any(word in it[0] for word in sys.argv[1:])]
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
                return name, *trial(folder, whole[:start] + "Unit {0}" + whole[end:])
            finally:
                free.put(folder)

        first = free.get()
        passed, _, log = trial(first, whole)
        free.put(first)
        if not passed:
            sys.exit("弱める前の版が通らない:\n" + log[-1500:])
        missed = []
        with concurrent.futures.ThreadPoolExecutor(AT_ONCE) as pool:
            for name, passed, lines, log in pool.map(weaken, asked):
                if not lines:
                    if not passed and not re.search(r"^found \d+ error", log, re.M):
                        sys.exit(f"検査が途中で止まった: {name}\n{log[-1500:]}")
                    missed.append(name)
    print("\n".join(missed))
    print(f"{len(asked)} 個のうち、補題が気付かなかったもの {len(missed)} 個")


main()
