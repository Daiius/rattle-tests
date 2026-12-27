"""`requests.txt` を読む。`make.py` と `try.py` が使う。"""
import pathlib
import re
from typing import NamedTuple

HERE = pathlib.Path(__file__).resolve().parent
SIMPLE = {"r": b"\r", "n": b"\n", "t": b"\t", "0": b"\0", "\\": b"\\"}


class Example(NamedTuple):
    name: str
    verdict: str            # yes, no, strict, unmet
    answer: tuple | None    # yes のときの (method, target, 全体の長さ)
    input: bytes


def unescape(text):
    def one(it):
        return bytes.fromhex(it[1][1:]) if it[1][0] == "x" and len(it[1]) == 3 else SIMPLE[it[1]]
    out, at = b"", 0
    for it in re.finditer(r"\\(x[0-9a-f]{2}|.)", text):
        out += text[at:it.start()].encode("ascii") + one(it)
        at = it.end()
    return out + text[at:].encode("ascii")


def load():
    found, names = [], set()
    for number, line in enumerate((HERE / "requests.txt").read_text().splitlines(), 1):
        if not line or line.startswith("#"):
            continue
        name, verdict, text = line.split(" | ", 2)
        words = verdict.split(" ")
        if name in names or words[0] not in ("yes", "no", "strict", "unmet") or len(words) != (4 if words[0] == "yes" else 1):
            raise SystemExit(f"requests.txt:{number}: 書き方が違う")
        names.add(name)
        input, answer = unescape(text), None
        if words[0] == "yes":
            # ヘッダーの終わりは最初の空行。一覧の答えだけから長さを決め、parser には頼らない
            answer = (words[1].encode(), words[2].encode(), input.index(b"\r\n\r\n") + 4 + int(words[3]))
        found.append(Example(name, words[0], answer, input))
    return found
