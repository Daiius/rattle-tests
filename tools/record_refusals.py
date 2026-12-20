#!/usr/bin/env python3
"""壊した版の「開始地点」と「結果」を broken/results.md に記録し、ビルドの中間生成物を消す。check.sh が呼ぶ。

開始地点は Rattle の commit と source のハッシュ、結果は拒否の理由である。同じ開始地点からなら、いつでも作り直せる。
"""
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG = ROOT / "out/broken.log"


def digest(folder):
    """フォルダーの中の、全ファイルの名前と中身のハッシュ。"""
    total = hashlib.sha256()
    for file in sorted(p for p in folder.rglob("*") if p.is_file()):
        total.update(str(file.relative_to(folder)).encode() + b"\0" + hashlib.sha256(file.read_bytes()).digest())
    return total.hexdigest()[:16]


def reasons():
    """log から、パッケージごとの error と goal を集める。"""
    found, package = {}, None
    for line in LOG.read_text(errors="replace").splitlines():
        if it := re.search(r"Checking the (?:theorem|contracts) of //([^\s:]+):.* failed", line):
            package = it[1]
        elif package and re.match(r"\s*(error:|goal )", line):
            found.setdefault(package, {})[" ".join(line.split())[:160]] = None
    return {name: list(lines) for name, lines in found.items()}


def drop_outputs(package):
    """bazel-bin の下の、このパッケージの分だけを消す。"""
    top = (ROOT / "bazel-bin").resolve()
    folder = (top / package).resolve()
    if folder.is_relative_to(top) and folder != top and "/broken/" in f"/{package}/" and folder.is_dir():
        subprocess.run(["chmod", "-R", "u+w", str(folder)], check=True)
        shutil.rmtree(folder)


why = reasons()
commit = subprocess.run(["git", "-C", str(ROOT.parent / "rattle"), "rev-parse", "HEAD"],
                        capture_output=True, text=True, check=True).stdout.strip()
groups = {}
for package in sys.argv[1:]:
    groups.setdefault(pathlib.PurePosixPath(package).parent, []).append(package)
for parent, packages in groups.items():
    text = [f"# 壊した版の検査結果\n\ncheck.sh が書き出す（手で直さない）。Rattle の commit は `{commit}`。\n"]
    for package in sorted(packages):
        text.append(f"## {pathlib.PurePosixPath(package).name}\n\nsource: `{digest(ROOT / package)}`\n")
        text.append("```\n" + "\n".join(why.get(package, ["拒否されていない"])) + "\n```\n")
    (ROOT / parent / "results.md").write_text("\n".join(text))
for package in sys.argv[1:]:
    drop_outputs(package)
