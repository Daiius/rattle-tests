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
              [("        let Some(answer) = perform(descriptor, errand) else {",
                "        perform(descriptor, errand);\n        let Some(answer) = perform(descriptor, errand) else {")]),
    "claims_all": ("一部しか書けなくても、全部書けたと返事をする。",
                   [("Ok(count) => Some(Answer { bytes: errand.bytes, count, is_late: false }),", "Ok(_count) => Some(Answer { bytes: errand.bytes, count: errand.size, is_late: false }),")]),
    "hides_failure": ("書けなかったのに、1 byte 進んだと返事をする。",
                      [("Some(Answer { bytes: errand.bytes, count: 0, is_late: false })", "Some(Answer { bytes: errand.bytes, count: 1, is_late: false })")]),
    "confuses_again": ("読めるものがまだないだけ（EAGAIN）なのに、終わったと返事をする。",
                       [("Err(error) => if error.0 == 11 { None } else { Some(Answer { bytes, count: 0, is_late: false }) },", "Err(_error) => Some(Answer { bytes, count: 0, is_late: false }),")]),
    "loses_errand": ("待つことになったとき、引き受けた頼みごとを忘れる。async 側は永久に返事をもらえない。",
                     [("            self.since = Some(since);\n", "            self.held = None;\n")]),
    "forgets_taking": ("引き受けたのに、mailbox を頼まれたままにしておく。もう一度引き受けてしまう。",
                       [("state.phase = Phase::Taken;", "state.phase = Phase::Asked(errand);")]),
    "keeps_answer": ("返事を渡したあとも、mailbox に残しておく。同じ bytes をもう一度受け取ってしまう。",
                     [("state.phase = Phase::Idle;", "state.phase = Phase::Done(answer);")]),
    "makes_up": ("まだ返事がないのに、空の返事が届いたことにする。",
                 [("                return None;\n            };\n            settle(own,",
                   "                return Some(Answer { bytes: [0; SIZE], count: 0, is_late: false });\n            };\n            settle(own,")]),
    "wrong_bytes": ("頼まれた bytes の代わりに 0 を書く。",
                    [("let (wanted, _rest) = errand.bytes.split_at(errand.size);",
                      "let zeros = [0; SIZE];\n    let (wanted, _rest) = zeros.split_at(errand.size);")]),
    "cuts_early": ("頼まれた長さより早く、1 秒を超えたところで打ち切る。", [("now - since > limit", "now - since > 1")]),
    "never_late": ("時間切れになっても、そのことを認めない。いつまでも待つ。", [("now >= since && now - since > limit", "false")]),
    "restarts_clock": ("やり直すたびに、待ち始めた時刻を今に戻す。時間切れにならない。", [("            self.since = Some(since);", "            self.since = Some(now);")]),
    "hides_late": ("時間切れで打ち切ったのに、そうではないと返事をする。", [("count: 0, is_late: true", "count: 0, is_late: false")]),
}
ECHO = {
    "skips": ("実際に書けた数より 1 byte 多く進める。1 byte 抜ける。", [("start += count;", "start += count + 1;")]),
    "repeats": ("書けた分を進めずに、先頭から書き直す。同じ bytes を 2 回返す。",
                [("let (_before, left) = arrived.split_at(start);", "let (_before, left) = arrived.split_at(0);")]),
    "greets": ("受け取る前に、頼まれていない 1 byte を送る。",
               [("    loop {\n        let answer = stream.read(LIMIT)", "    stream.write(&[33], LIMIT).await;\n    loop {\n        let answer = stream.read(LIMIT)")]),
    "reads_ahead": ("受け取ったものを返さずに、次を読む。", [("        let answer = stream.read(LIMIT).await;", "        stream.read(LIMIT).await;\n        let answer = stream.read(LIMIT).await;")]),
    "hangs_up": ("1 回返しただけで、相手が続けて送るかもしれないのに閉じる。",
                 [("            start += count;\n        }\n", "            start += count;\n        }\n        return stream;\n")]),
    "other_connection": ("頼まれた接続とは別の file descriptor を読み書きする。", [("driver.work(descriptor, now)", "driver.work(1, now)")]),
    "greedy": ("1 つの番で、1000 回まで読み書きする。送り続ける接続が、ほかを待たせる。", [("const BUDGET: usize = 64;", "const BUDGET: usize = 1000;")]),
    "hides_pause": ("譲っただけなのに、待ちになったと言う。知らせはもう来ないので、その接続が止まる。", [("    is_paused\n}", "    false\n}")]),
    "sleeps_anyway": ("譲った接続が残っているのに、残っていないことにして眠る。", [("        if paused[number] {\n            return true;", "        if paused[number] {\n            return false;")]),
    "ignores_news": ("epoll の知らせに応じない。", [("                ready[number] = true;", "                ready[number] = false;")]),
    "wrong_mark": ("どの接続も slot 0 の目印で epoll に登録する。知らせが別の接続のものになる。", [("welcome(listener, epoll, number as u8, now)", "welcome(listener, epoll, 0, now)")]),
    "leaks": ("終わった接続を閉じずに、別の file descriptor を閉じる。", [("        unsafe { linux::close(descriptor) };\n    }\n    is_paused", "        unsafe { linux::close(0) };\n    }\n    is_paused")]),
    "closes_waiting": ("待っているだけの接続を、終わったことにして閉じる。",
                       [("return (Some(Running { descriptor, driver, future }), false);", "return (None, false);")]),
    "ignores_late": ("時間切れになった接続に、番を回さない。知らせが来ないので、いつまでも残る。",
                     [("Some(running) => running.driver.is_over(now),", "Some(_running) => false,")]),
    "waits_long": ("決めた 10 秒ではなく、1 時間まで待つ。", [("const LIMIT: u64 = 10;", "const LIMIT: u64 = 3600;")]),
    "wrong_time": ("この周に読んだ時刻ではなく、時計が読めなかったことにして番を回す。待っている接続が、すぐに時間切れになる。",
                   [("turn(&mut slots[number], is_ready, now)", "turn(&mut slots[number], is_ready, None)")]),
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
