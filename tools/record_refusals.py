#!/usr/bin/env python3
"""壊した版がすべて拒否されたかを out/broken.log から判定する。check.sh が呼ぶ。拒否の理由が壊した所を指しているかは、refusal_place.py が見る。

「開始地点」と「結果」を broken/results.md に記録し、ビルドの中間生成物を消す。一部だけを検査したときは、その版の節だけを差し替える。

開始地点は Rattle の commit と source のハッシュ、結果は拒否の理由である。同じ開始地点からなら、いつでも作り直せる。
"""
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

from refusal_place import complaint

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG = ROOT / "out/broken.log"


def digest(folder):
    """フォルダーの中の、全ファイルの名前と中身のハッシュ。"""
    total = hashlib.sha256()
    for file in sorted(p for p in folder.rglob("*") if p.is_file()):
        total.update(str(file.relative_to(folder)).encode() + b"\0" + hashlib.sha256(file.read_bytes()).digest())
    return total.hexdigest()[:16]


def reasons():
    """log から、パッケージごとの error と goal と、error の場所を集める。

    検査が「証明が正しくない」と答えて終わったもの（Exit 1）だけを数える。メモリ不足や timeout で止まったものは、拒否ではない。
    """
    found, places, package, waiting = {}, {}, None, False
    for line in LOG.read_text(errors="replace").splitlines():
        if it := re.search(r"Checking the (?:theorem|contracts) of //([^\s:]+):.* failed: \(Exit 1\)", line):
            package, waiting = it[1], False
        elif line.startswith("ERROR:"):
            package = None
        elif package and waiting and (it := re.match(r"\s*--> (\S+?):(\d+):", line)):
            places[package][-1] = (places[package][-1][0], (it[1], int(it[2])))
            waiting = False
        elif package and re.match(r"\s*(error:|goal )", line):
            found.setdefault(package, {})[" ".join(line.split())[:160]] = None
            if line.startswith("error:"):
                places.setdefault(package, []).append((line, None))
                waiting = True
    return {name: list(lines) for name, lines in found.items()}, places


def drop_outputs(package):
    """bazel-bin の下の、このパッケージの分だけを消す。"""
    top = (ROOT / "bazel-bin").resolve()
    folder = (top / package).resolve()
    if folder.is_relative_to(top) and folder != top and "/broken/" in f"/{package}/" and folder.is_dir():
        subprocess.run(["chmod", "-R", "u+w", str(folder)], check=True)
        shutil.rmtree(folder)


packages = sys.argv[1:]
why, places = reasons()
missed = [package for package in packages if not why.get(package)]
for package in missed:
    print(f"拒否されていない: {package}")
# 拒否はされたが、壊した所が見つかったとは言えないもの
doubtful = {package: it for package in packages if why.get(package) and (it := complaint(package, places.get(package, [])))}
for package, it in doubtful.items():
    print(f"理由が違う: {package}: {it}")
print(f"正しく拒否された: {len(packages) - len(missed) - len(doubtful)} / {len(packages)} 件")

# CI の image に入れた Rattle には git の履歴がない。記録は手元で付けるものなので、そのときは省く。
if (ROOT.parent / "rattle/.git").exists():
    commit = subprocess.run(["git", "-C", str(ROOT.parent / "rattle"), "rev-parse", "--short=9", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    for parent in {(ROOT / package).parent for package in packages}:
        given = {package for package in packages if (ROOT / package).parent == parent}
        file = parent / "results.md"
        sections = {}
        if given != {str(it.parent.relative_to(ROOT)) for it in parent.glob("*/BUILD.bazel")} and file.exists():
            sections = {it.split("\n", 1)[0]: it for it in file.read_text().split("\n## ")[1:]}
            # 定義を消した版の節は残さない
            sections = {name: it for name, it in sections.items() if (parent / name / "BUILD.bazel").exists()}
        for package in given:
            name = pathlib.PurePosixPath(package).name
            lines = "\n".join(why.get(package, ["拒否されていない"]))
            sections[name] = f"{name}\n\nsource: `{digest(ROOT / package)}`、Rattle: `{commit}`\n\n```\n{lines}\n```\n"
        file.write_text("# 壊した版の検査結果\n\ncheck.sh が書き出す（手で直さない）。\n"
                        + "".join(f"\n## {sections[name]}" for name in sorted(sections)))
for package in packages:
    drop_outputs(package)
sys.exit(bool(missed or doubtful))
