#!/usr/bin/env python3
"""`requests.txt` から `proofs/Requests.antt` を作る。`--check` を付けると、今のものと同じかどうかだけを調べる（../../check.sh が呼ぶ）。"""
import re
import sys

from examples import HERE, load

HEAD = """\
-- `make.py` が `requests.txt` から作る。手で直さない。
-- 1 つの例につき 1 つ、文法（`Request`）が一覧の答えのとおりに読むこと、または、どう区切っても読めないことを示す。

from Prim.Native.Nat use ℕ
from Rattle.request.specs use Header, Request, text
from Rattle.request.specs.Lemmas.Meaning use refused, sound
from std.List use List, [], ◌++◌, ◌∷◌
from std.Path use refl

abbrev Reads : (input method target : List ℕ) (size : ℕ) → Type 0
Reads input method target size = (headers : List Header) × (body : List ℕ) × Request input method target size headers body

abbrev Refuses : (input : List ℕ) → Type 0
Refuses input = (method target : List ℕ) (size : ℕ) (headers : List Header) (body : List ℕ)
    → Request input method target size headers body → ⊥
"""


def term(data):
    """byte の列。文字で書けるところは文字で書く。"""
    parts = []
    for it in re.finditer(rb'[ !#-\[\]-~]+|[^ !#-\[\]-~]+', data):
        piece = it[0]
        if re.fullmatch(rb'[ !#-\[\]-~]+', piece):
            parts.append(f'text "{piece.decode()}"')
        else:
            parts.append(f"[ {', '.join(map(str, piece))} ]")
    return " ++ ".join(parts) or "[]"


def render():
    out = [HEAD]
    for it in load():
        out.append(f"abbrev {it.name}_input : List ℕ\n{it.name}_input = {term(it.input)}\n")
        if it.answer:
            method, target, size = it.answer
            goal = f"{it.name}_input ({term(method)}) ({term(target)}) {size}"
            out.append(f"{it.name} : Reads {goal}\n{it.name} = sound {goal} refl\n")
        else:
            out.append(f"{it.name} : Refuses {it.name}_input\n{it.name} = refused {it.name}_input refl\n")
    return "\n".join(out)


if __name__ == "__main__":
    file, new = HERE / "proofs/Requests.antt", render()
    if sys.argv[1:] == ["--check"]:
        if not file.exists() or file.read_text() != new:
            raise SystemExit("httpd/examples/proofs/Requests.antt が requests.txt と合わない。httpd/examples/make.py を実行する")
    else:
        file.write_text(new)
        print(f"{sum(it.answer is not None for it in load())} 件を読み、{sum(it.answer is None for it in load())} 件を断る")
