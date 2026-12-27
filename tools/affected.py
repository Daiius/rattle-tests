#!/usr/bin/env python3
"""変えた crate と、それに依存する crate のフォルダーを 1 行ずつ出す。 例: tools/affected.py origin/main

比べるのは、指定した commit との共通の祖先と、いまの作業ツリー（commit していない変更も含む）。
`all` を渡すと、正しい版をすべてと、手で作った壊した版を出す。

壊した版は、変えた crate 自身の分と、中身が変わったものだけを出す。依存する側の分は出さないので、全部を見るには `./check.sh` を使う。
make_broken.py で作る版は commit していないので、先に作っておくこと。
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
# 変わったら `all` と同じ範囲を検査し直すもの。検査の仕組みそのものも含む（壊れていれば、以後の検査が信用できない）
COMMON = {"MODULE.bazel", "MODULE.bazel.lock", ".bazelrc", ".bazelversion", "check.sh", "ci/image", "ci/run.sh",
          "tools/affected.py", "tools/bazel.sh", "tools/record_refusals.py", "tools/refusal_place.py", ".github/workflows/proofs.yml"}


def git(*words):
    return subprocess.run(["git", "-C", str(ROOT), *words], capture_output=True, text=True, check=True).stdout


def files_by(*words):
    """git が `-z` で出す file の名前。`-z` がないと、日本語の名前が引用符付きの別の形になる。"""
    return [it for it in git(*words).split("\0") if it]


def is_broken(folder):
    return "/broken/" in f"/{folder}/"


def folders_of(files):
    return {file.removesuffix("/BUILD.bazel") for file in files if file.endswith("/BUILD.bazel")}


def deps_of(folder):
    """同じリポジトリの中の依存先。`//a/b` と `//a/b:b` は同じもの。"""
    return set(re.findall(r'"//([^":]+)(?::[^"]*)?"', (ROOT / folder / "BUILD.bazel").read_text())) - {"visibility"}


def rebuilt(start, broken):
    """make_broken.py で作る版のうち、`start` のときと中身が違うもの。"""
    def contents(folder):
        return {file.relative_to(folder): file.read_bytes() for file in folder.rglob("*") if file.is_file()}

    with tempfile.TemporaryDirectory() as place:
        tar = subprocess.run(["git", "-C", str(ROOT), "archive", start], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", place], input=tar, check=True)
        for script in pathlib.Path(place).glob("*/make_broken.py"):
            subprocess.run([sys.executable, str(script)], check=True, stdout=subprocess.DEVNULL)
        return {it for it in broken if contents(ROOT / it) != contents(pathlib.Path(place) / it)}


def affected(base):
    folders = folders_of(str(it.relative_to(ROOT)) for it in ROOT.glob("*/**/BUILD.bazel"))
    folders = {it for it in folders if not it.startswith("bazel-")}
    broken = {it for it in folders if is_broken(it)}
    crates = {it: deps_of(it) for it in folders - broken}
    by_hand = folders_of(files_by("ls-files", "-z", "*/broken/*BUILD.bazel")) & broken
    everything = sorted(crates) + sorted(by_hand)
    if base == "all":
        return everything

    start = git("merge-base", base, "HEAD").strip()
    changed = files_by("diff", "-z", "--name-only", "--no-renames", start) + files_by("ls-files", "-z", "--others", "--exclude-standard")
    if COMMON & set(changed):
        return everything

    # 消した crate も変更に数える。依存する側の `deps` が残っていれば、それを検査して見つける
    known = folders | folders_of(files_by("ls-tree", "-r", "-z", "--name-only", start))
    touched = {next((str(it) for it in pathlib.PurePosixPath(file).parents if str(it) in known), None) for file in changed} - {None}
    good = {it for it in touched if not is_broken(it)}
    while more := {it for it, deps in crates.items() if deps & good} - good:
        good |= more

    bad = (touched & broken) | rebuilt(start, broken)
    for crate in touched & set(crates):
        area, name = crate.split("/")[0], crate.split("/")[-1]
        own = {it for it in broken if it.startswith(f"{area}/broken/{name}_")}
        # 名前で結び付かない、手で作った版。どの crate のものか分からないので、ライブラリ以外を変えたときに全部見る
        if not own and "/parts/" not in crate:
            own = {it for it in by_hand if it.startswith(f"{area}/broken/")}
        bad |= own
    return sorted(good & set(crates)) + sorted(bad)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("使い方: tools/affected.py 比べる commit")
    print("\n".join(affected(sys.argv[1])))
