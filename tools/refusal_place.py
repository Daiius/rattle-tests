"""壊した版が、壊した所を理由に拒否されたかを調べる。record_refusals.py が使う。

- 名前が変わっただけの error は、証拠に数えない。コードの形が変われば、約束が弱くても出るからである。
- 残った error のうち 1 つは、壊した関数の証明か、その関数の約束を示せないという goal でなければならない。
  Rattle は関数を 1 つずつ証明するので、関数の中を壊せば、その関数で落ちる。壊した関数は、元の crate と見比べて決める。
"""
import difflib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FUNCTION = re.compile(r"\s*(?:pub(?:\([^)]*\))? )?(?:const )?(?:async )?(?:unsafe )?fn (\w+)")
ITEM = re.compile(r"(?:pub(?:\([^)]*\))? )?(?:const|static|struct|enum|type)\s+(\w+)")
PROOF = re.compile(r"(?:\s*pub |(?=[^\s]))(?!from |use |mod |open |--)([^\s:{(]+)")
RENAMED = re.compile(r"has no field|has no `|is not in scope|may have been moved|no function's name")


def original(package):
    """`httpd/broken/web_file_x` の元の `httpd/servers/web_file`。手で作った版には、元がない。"""
    area, _, name = package.partition("/broken/")
    homes = [home for group in ("servers", "parts") for home in (ROOT / area / group).glob("*") if name.startswith(home.name + "_")]
    return max(homes, key=lambda home: len(home.name), default=None)


def enclosing(lines, at):
    """`at` 行目（0 から）を含む関数か、const などの項目。(関数か, 名前)"""
    for number in range(at, -1, -1):
        if it := FUNCTION.match(lines[number]):
            return True, it[1]
        if it := ITEM.match(lines[number]):
            return False, it[1]
    return False, ""


def broken_functions(package):
    """壊した関数の名前。const などを変えたなら、それを使う関数。元がなければ None。"""
    home, found = original(package), set()
    if not home:
        return None
    for file in sorted((home / "src").rglob("*.rt")):
        old = file.read_text().splitlines()
        new = (ROOT / package / file.relative_to(home)).read_text().splitlines()
        if new[:1] and new[0].startswith("//! わざと壊した版"):
            new = new[3:]
        for kind, start, end, _, _ in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
            if kind == "equal":
                continue
            for at in range(start, max(end, start + 1)):
                is_function, name = enclosing(old, min(at, len(old) - 1))
                if is_function:
                    found.add(name)
                elif name:
                    users = [enclosing(old, number) for number, line in enumerate(old) if re.search(rf"\b{name}\b", line)]
                    found |= {user for is_function, user in users if is_function}
    return found


def place_of(file, line):
    """error の出た行を含む、証明か関数の名前。"""
    lines = (ROOT / file).read_text().splitlines()
    if file.endswith(".rt"):
        return enclosing(lines, line - 1)[1]
    return next((it[1] for number in range(line - 1, -1, -1) if (it := PROOF.match(lines[number]))), "")


def complaint(package, errors):
    """拒否が証拠にならなければ、その理由。`errors` は (error の行, (file, 行番号) か None) の列。"""
    real = [place for text, place in errors if not RENAMED.search(text)]
    if not real:
        return "名前が変わったことだけを理由に拒否された"
    wanted = broken_functions(package)
    if wanted is None:
        return None
    places = {place_of(*place) for place in real if place and (ROOT / place[0]).is_file()}
    if any(re.search(rf"(^|-){re.escape(name)}(-|$)", place) for name in wanted for place in places):
        return None
    return f"壊したのは {'・'.join(sorted(wanted)) or '?'} なのに、{'・'.join(sorted(places)[:4]) or '?'} で拒否された"
