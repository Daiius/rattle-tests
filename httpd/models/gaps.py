#!/usr/bin/env python3
"""model を 1 か所ずつ間違え、どの law が気付くかと、証明が通らなくなるかを見る。元の file は変えない（写しで試す）。
  httpd/models/gaps.py             全部の model を試し、それぞれの results.md を書き直す
  httpd/models/gaps.py oauth       その model だけ

間違いは 2 通り。
  手書き  `changes.py` にある、起こりそうな間違い。law の試験と証明の両方で試す
  自動    数を 1 増やす、比較と true・false を取り替える、`cond` の枝を入れ替える、変数を同じ節の別の変数にする、`∷` の片方を落とす。law の試験だけ

どの law も気付かない間違いは、law か、試す入力の抜けの候補。直ちに誤りとは限らない（書き換えても意味が同じこともある）。
"""
import concurrent.futures
import json
import pathlib
import re
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
ANTT = ROOT.parent / "rattle/rattle/build/cargo/release/antt"
WEAKEN = ROOT / "tools/weaken_specs.py"
AT_ONCE = 6


def antt(folder, *words):
    return subprocess.run(["nice", "-n", "10", ANTT, *words], cwd=folder, capture_output=True, text=True, timeout=200)


def items(text):
    """「[] ∷ (x ∷ []) ∷ … ∷ []」を、いちばん外の ∷ で分ける。"""
    depth, parts, now = 0, [], ""
    for letter in text:
        depth += (letter in "([") - (letter in ")]")
        if letter == "∷" and depth == 0:
            parts.append(now.strip())
            now = ""
        else:
            now += letter
    return parts


class Model:
    def __init__(self, name):
        self.folder = HERE / name
        self.about = runpy.run_path(str(self.folder / "changes.py"))
        self.text = (self.folder / "src/Model.antt").read_text()

    def copy(self, text, place):
        """model を `text` にした写しを作る。写しの中では相対パスが切れるので、絶対パスに直す。"""
        place = pathlib.Path(place)
        shutil.copytree(self.folder / "src", place / "src")
        project = json.loads((self.folder / "antt-project.json").read_text())
        project["mounts"] = {name: str((self.folder / path).resolve()) for name, path in project["mounts"].items()}
        (place / "antt-project.json").write_text(json.dumps(project))
        (place / "src/Model.antt").write_text(text)
        return place

    def noticed(self, text):
        """law ごとに、気付いたか。model の型が合わなければ None。"""
        with tempfile.TemporaryDirectory() as place:
            place, parts = self.copy(text, place), []
            if antt(place, "check", "src/Model.antt").returncode:
                return None
            for test in self.about["TESTS"]:
                ran = antt(place, "nf", "src/Inputs.antt", test)
                shown = " ".join(" ".join(it for it in ran.stdout.splitlines() if ": note:" not in it).split())
                if ran.returncode or not shown:
                    sys.exit(f"{self.folder.name} の {test} を計算できない:\n{(ran.stdout + ran.stderr)[:800]}")
                # 1 つ目の一覧は law ごとの反例、2 つ目からは、それぞれ 1 つの law の反例
                parts += items(shown) if test == self.about["TESTS"][0] else [shown]
            if len(parts) != len(self.about["LAWS"]):
                sys.exit(f"{self.folder.name}: law の数が合わない（{len(parts)}）")
            return [it != "[]" for it in parts]

    def proved(self, text):
        with tempfile.TemporaryDirectory() as place:
            return antt(self.copy(text, place), "check", f"src/{self.about['PROOF']}.antt").returncode == 0

    def by_hand(self):
        for name, *rest in self.about["CHANGES"]:
            more = [it for it in rest if isinstance(it, tuple)]
            text = self.text
            for old, new, extra in [(*[it for it in rest if isinstance(it, str)], "")[:3], *more]:
                if text.count(old) != 1 or old == new:
                    sys.exit(f"{self.folder.name}「{name}」: 変える所が 1 つに決まらない（{text.count(old)} か所）: {old}")
                text = text.replace(old, new)
                if extra:
                    text = text.replace("\n" + self.about["BEFORE"], "\n" + extra.strip("\n") + "\n\n" + self.about["BEFORE"], 1)
            yield name, text

    def by_rule(self):
        # 値の変え方は、仕様を弱める道具と同じものを使う
        space = {"__file__": str(WEAKEN)}
        exec(WEAKEN.read_text().rsplit("\nmain()", 1)[0], space)
        for name, start, end, new in space["values"](self.text):
            yield name, self.text[:start] + new + self.text[end:]
        makers = {"none", "some", *re.findall(r"^  (\w+) :", self.text, re.M)}
        for clause in re.finditer(r"^(\w+)([^\n:=]*)=((?:[^\n]*\n)(?:  [^\n]*\n)*)", self.text, re.M):
            names = [it for it in dict.fromkeys(re.findall(r"[a-z]\w*", clause[2])) if it not in makers]
            start = clause.start(3)
            for it in re.finditer(r"(?<![\w.])[a-z]\w*(?!\w)", clause[3]):
                for other in names if it[0] in names else []:
                    if other != it[0]:
                        before = " ".join(clause[3][:it.start()].split())[-30:]
                        yield (f"{clause[1]}{clause[2].rstrip()}: 「{before} {it[0]}」の {it[0]} を {other} に",
                               self.text[:start + it.start()] + other + self.text[start + it.end():])
            for it in re.finditer(r"(\([^()]*\)|\w+) ∷ (?=[^\n])", clause[3]):
                yield f"{clause[1]}{clause[2].rstrip()}: 「{it[0].strip()}」を落とす", self.text[:start + it.start()] + self.text[start + it.end():]

    def report(self):
        hand, rule, laws = list(self.by_hand()), list(self.by_rule()), self.about["LAWS"]
        if any(self.noticed(self.text)) or not self.proved(self.text):
            sys.exit(f"{self.folder.name}: 元の model が law か証明に合わない")
        with concurrent.futures.ThreadPoolExecutor(AT_ONCE) as pool:
            tested = list(pool.map(lambda it: self.noticed(it[1]), hand))
            proofs = list(pool.map(lambda it: self.proved(it[1]), hand))
            ruled = list(pool.map(lambda it: self.noticed(it[1]), rule))
        for (name, _), parts in zip(hand, tested):
            if parts is None:
                sys.exit(f"{self.folder.name}「{name}」: 型が合わない")
        fit = [(name, parts) for (name, _), parts in zip(rule, ruled) if parts is not None]
        missed = [name for name, parts in fit if not any(parts)]
        lines = ["# model をわざと間違えた結果", "", "`../gaps.py` が書く。手では直さない。● は気付いたもの。「証明」の列は、証明が通らなくなったもの。", "",
                 f"## 手書きの間違い（{len(hand)} 個。どの law も気付かないもの {sum(not any(it) for it in tested)} 個）", "",
                 "| 間違い | " + " | ".join(laws) + " | 証明 |", "|" + "---|" * (len(laws) + 2)]
        lines += [f"| {name} | " + " | ".join("●" if it else "" for it in [*parts, not proof]) + " |" + ("" if any(parts) else " ← 気付く law がない")
                  for (name, _), parts, proof in zip(hand, tested, proofs)]
        lines += ["", f"## 自動の間違い（型の合うもの {len(fit)} 個。どの law も気付かないもの {len(missed)} 個）", "", *(f"- `{name}`" for name in missed)]
        (self.folder / "results.md").write_text("\n".join(lines).rstrip() + "\n")
        print(f"{self.folder.name}: 手書き {len(hand)} 個のうち気付かない {sum(not any(it) for it in tested)}、自動 {len(fit)} 個のうち気付かない {len(missed)}", flush=True)


for name in sys.argv[1:] or sorted(it.parent.name for it in HERE.glob("*/changes.py")):
    Model(name).report()
