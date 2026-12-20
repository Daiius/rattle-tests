#!/usr/bin/env python3
"""driver/ と echo/ を写し、コードを数か所だけ壊した版を broken/ に作り直す。考え方は httpd/make_broken.py と同じ。

元を変えたら実行し、../check.sh runtime で、すべて拒否されることを確かめる。
`--check` を付けると、broken/ が今の元から作ったものと同じかどうかだけを調べる（check.sh が呼ぶ）。
`broken/pieces_writes_thrice` は手で作ったもので、ここでは扱わない。
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
ONLY_CHECK = sys.argv[1:] == ["--check"]

# 名前: (説明, [(元の文, 壊した文), ...])
DRIVER = {
    "twice": ("頼まれた system call を 2 回行い、履歴には 1 回分しか残さない。",
              [("        let answer = perform(descriptor, errand);\n",
                "        perform(descriptor, errand);\n        let answer = perform(descriptor, errand);\n")]),
    "claims_all": ("一部しか書けなくても、全部書けたと返事をする。",
                   [("Ok(count) => Answer { bytes: errand.bytes, count },", "Ok(_count) => Answer { bytes: errand.bytes, count: errand.size },")]),
    "hides_failure": ("書けなかったのに、1 byte 進んだと返事をする。",
                      [("Err(_error) => Answer { bytes: errand.bytes, count: 0 },", "Err(_error) => Answer { bytes: errand.bytes, count: 1 },")]),
    "forgets_taking": ("引き受けたのに、mailbox を頼まれたままにしておく。もう一度引き受けてしまう。",
                       [("state.phase = Phase::Taken;", "state.phase = Phase::Asked(errand);")]),
    "keeps_answer": ("返事を渡したあとも、mailbox に残しておく。同じ bytes をもう一度受け取ってしまう。",
                     [("state.phase = Phase::Idle;", "state.phase = Phase::Done(answer);")]),
    "makes_up": ("まだ返事がないのに、空の返事が届いたことにする。",
                 [("                return None;\n            };\n            settle(own,",
                   "                return Some(Answer { bytes: [0; SIZE], count: 0 });\n            };\n            settle(own,")]),
    "wrong_bytes": ("頼まれた bytes の代わりに 0 を書く。",
                    [("let (wanted, _rest) = errand.bytes.split_at(errand.size);",
                      "let zeros = [0; SIZE];\n    let (wanted, _rest) = zeros.split_at(errand.size);")]),
}
ECHO = {
    "claims_whole": ("途中で書けなくなったのに、全部返したと言う。", [("return (stream, false);", "return (stream, true);")]),
    "skips": ("実際に書けた数より 1 byte 多く進める。1 byte 抜ける。", [("start += count;", "start += count + 1;")]),
    "repeats": ("書けた分を進めずに、先頭から書き直す。同じ bytes を 2 回返す。",
                [("let (_before, left) = arrived.split_at(start);", "let (_before, left) = arrived.split_at(0);")]),
    "greets": ("受け取る前に、頼まれていない 1 byte を送る。",
               [("    loop {\n        let answer = stream.read()", "    stream.write(&[33]).await;\n    loop {\n        let answer = stream.read()")]),
    "other_connection": ("頼まれた接続とは別の file descriptor へ送る。",
                         [("driver.run(descriptor, echo(stream))", "driver.run(1, echo(stream))")]),
}


def made(source, short, why, changes):
    name = f"{source}_{short}"
    files = {}
    for file in sorted((ROOT / source).rglob("*")):
        if not file.is_file():
            continue
        text = file.read_text().replace(f"Rattle.{source}.", f"Rattle.{name}.").replace(f'name = "{source}"', f'name = "{name}"')
        if file.name in ("main.rt", "lib.rt"):
            for old, new in changes:
                assert text.count(old) == 1, f"{name}: 壊す場所が 1 つに決まらない（{text.count(old)} か所）: {old}"
                text = text.replace(old, new)
            text = f"//! わざと壊した版: {why}\n//! 拒否されるのが正しい。\n//!\n" + text
        files[ROOT / "broken" / name / file.relative_to(ROOT / source)] = text
    return files


files = {}
for source, table in {"driver": DRIVER, "echo": ECHO}.items():
    for short, (why, changes) in table.items():
        files |= made(source, short, why, changes)
if ONLY_CHECK:
    old = [str(path.relative_to(ROOT)) for path, text in files.items() if not path.exists() or path.read_text() != text]
    if old:
        sys.exit(f"broken/ が古い（{len(old)} 件。{old[0]} など）。runtime/make_broken.py で作り直す")
    sys.exit()
for path, text in files.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
print(f"作り直した: driver {len(DRIVER)} 件、echo {len(ECHO)} 件")
