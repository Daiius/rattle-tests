#!/usr/bin/env python3
"""servers/ と parts/ の crate を写し、コードを数か所だけ壊した版を broken/ に作り直す。考え方は httpd/make_broken.py と同じ。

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
              [("        let Some(answer) = perform(descriptor, errand, now) else {",
                "        perform(descriptor, errand, now);\n        let Some(answer) = perform(descriptor, errand, now) else {")]),
    "claims_all": ("一部しか書けなくても、全部書けたと返事をする。",
                   [("Ok(count) => Some(Answer::of(errand.bytes, count, false, now)),", "Ok(_count) => Some(Answer::of(errand.bytes, errand.size, false, now)),")]),
    "hides_failure": ("書けなかったのに、1 byte 進んだと返事をする。",
                      [("Some(Answer::of(errand.bytes, 0, false, now))", "Some(Answer::of(errand.bytes, 1, false, now))")]),
    "confuses_again": ("読めるものがまだないだけ（EAGAIN）なのに、終わったと返事をする。",
                       [("Err(error) => if error.0 == 11 { None } else { Some(Answer::of(bytes, 0, false, now)) },", "Err(_error) => Some(Answer::of(bytes, 0, false, now)),")]),
    "loses_errand": ("待つことになったとき、引き受けた頼みごとを忘れる。async 側は永久に返事をもらえない。",
                     [("            self.since = Some(since);\n", "            self.held = None;\n")]),
    "forgets_taking": ("引き受けたのに、mailbox を頼まれたままにしておく。もう一度引き受けてしまう。",
                       [("state.phase = Phase::Taken;", "state.phase = Phase::Asked(errand);")]),
    "keeps_answer": ("返事を渡したあとも、mailbox に残しておく。同じ bytes をもう一度受け取ってしまう。",
                     [("state.phase = Phase::Idle;", "state.phase = Phase::Done(answer);")]),
    "makes_up": ("まだ返事がないのに、空の返事が届いたことにする。",
                 [("                return None;\n            };\n            settle(own,",
                   "                return Some(Answer::of([0; SIZE], 0, false, None));\n            };\n            settle(own,")]),
    "wrong_bytes": ("頼まれた bytes の代わりに 0 を書く。",
                    [("let (wanted, _rest) = errand.bytes.split_at(errand.size);\n    match io::write",
                      "let zeros = [0; SIZE];\n    let (wanted, _rest) = zeros.split_at(errand.size);\n    match io::write")]),
    "cuts_early": ("頼まれた長さより早く、1 秒を超えたところで打ち切る。", [("now - since > limit", "now - since > 1")]),
    "never_late": ("時間切れになっても、そのことを認めない。いつまでも待つ。", [("now >= since && now - since > limit", "false")]),
    "restarts_clock": ("やり直すたびに、待ち始めた時刻を今に戻す。時間切れにならない。", [("            self.since = Some(since);", "            self.since = Some(now);")]),
    "forgets_start": ("全体の長さを頼まれたのに、進むたびに計り直す。", [("if was_read == is_read(errand.kind) { since } else { now }", "if was_read == is_read(errand.kind) { now } else { now }")]),
    "carries_over": ("計り始めを、読む処理から書く処理へ引き継ぎ、同じ処理が続くときに今へ進める。受信に 9 秒かかると、応答には 1 秒しか残らない。",
                     [("if was_read == is_read(errand.kind) { since } else { now }", "if was_read == is_read(errand.kind) { now } else { since }")]),
    "keeps_start": ("1 回ごとに計る処理が終わっても、計り始めを今に進めない。次のリクエストを 9 秒待つと、受信には 1 秒しか残らない。",
                    [("        Limit::Each(_) => now,\n        Limit::Total(_) => since,", "        Limit::Each(_) => since,\n        Limit::Total(_) => since,")]),
    "resets_start": ("全体で計る処理が進むたびに、計り始めを今に進める。少しずつ送る相手を切れない。",
                     [("        Limit::Each(_) => now,\n        Limit::Total(_) => since,", "        Limit::Each(_) => now,\n        Limit::Total(_) => now,")]),
    "hides_time": ("処理が終わった時刻の代わりに、時計が読めなかったと返事をする。", [("perform(descriptor, errand, now) else", "perform(descriptor, errand, None) else")]),
    "hides_late": ("時間切れで打ち切ったのに、そうではないと返事をする。", [("Answer::of([0; SIZE], 0, true, now)", "Answer::of([0; SIZE], 0, false, now)")]),
    "follows_symlinks": ("symlink をたどり、作業フォルダーの外も開けるようにする。", [("0, 0, 14, 0, 0", "0, 0, 0, 0, 0")]),
    "hides_open": ("開けなかったのに、開けたと返事をする。", [("return Answer { bytes, count: 0, is_late: false, is_failed: true, file: 0, at: None };", "return Answer { bytes, count: 0, is_late: false, is_failed: false, file: 0, at: None };")]),
    "other_file": ("開いた file とは別の file descriptor を、開いたものとして返す。", [("file: answer as u32, at: None }", "file: 0, at: None }")]),
    "hides_read_error": ("file の読み取りに失敗したのに、終わりまで読んだと返事をする。",
                         [("Err(_) => Answer { bytes, count: 0, is_late: false, is_failed: true, file: 0, at: None },", "Err(_) => Answer { bytes, count: 0, is_late: false, is_failed: false, file: 0, at: None },")]),
    "closes_stream": ("file ではなく、番号 0 を閉じる。", [("linux::close(errand.file)", "linux::close(0)")]),
    "waits_for_file": ("file の処理の頼みごとを、接続の読み書きとして行う。", [("        if is_on_file(errand.kind) {\n            self.post", "        if false {\n            self.post")]),
}
# 複数の接続を進める部分
SERVER = {
    "wrong_start": ("受け付けた時刻の代わりに、時計が読めなかったとして会話を始める。", [("= open(now);", "= open(None);")]),
    "lies_start": ("会話に、受け付けた時刻ではないものを渡す。", [("begin(stream, now)", "begin(stream, None)")]),
    "other_connection": ("頼まれた接続とは別の file descriptor を読み書きする。", [("driver.work(descriptor, now)", "driver.work(1, now)")]),
    "greedy": ("1 つの番で、1000 回まで読み書きする。送り続ける接続が、ほかを待たせる。", [("const BUDGET: usize = 64;", "const BUDGET: usize = 1000;")]),
    "hides_pause": ("譲っただけなのに、待ちになったと言う。知らせはもう来ないので、その接続が止まる。", [("    is_paused\n}", "    false\n}")]),
    "sleeps_anyway": ("譲った接続が残っているのに、残っていないことにして眠る。", [("        if paused[number] {\n            return true;", "        if paused[number] {\n            return false;")]),
    "ignores_news": ("epoll の知らせに応じない。", [("                ready[number] = true;", "                ready[number] = false;")]),
    "wrong_mark": ("どの接続も slot 0 の目印で epoll に登録する。知らせが別の接続のものになる。", [("welcome(listener, epoll, number as u8, now, begin)", "welcome(listener, epoll, 0, now, begin)")]),
    "leaks": ("終わった接続を閉じずに、別の file descriptor を閉じる。", [("        unsafe { linux::close(descriptor) };\n    }\n    is_paused", "        unsafe { linux::close(0) };\n    }\n    is_paused")]),
    "closes_waiting": ("待っているだけの接続を、終わったことにして閉じる。",
                       [("return (Some(Running { descriptor, driver, future }), false);", "return (None, false);")]),
    "ignores_late": ("時間切れになった接続に、番を回さない。知らせが来ないので、いつまでも残る。",
                     [("Some(running) => running.driver.is_over(now),", "Some(_running) => false,")]),
    "wrong_time": ("この周に読んだ時刻ではなく、時計が読めなかったことにして番を回す。待っている接続が、すぐに時間切れになる。",
                   [("turn(&mut slots[number], is_ready, now)", "turn(&mut slots[number], is_ready, None)")]),
}
# 会話の部分
ECHO = {
    "skips": ("実際に書けた数より 1 byte 多く進める。1 byte 抜ける。", [("start += count;", "start += count + 1;")]),
    "repeats": ("書けた分を進めずに、先頭から書き直す。同じ bytes を 2 回返す。",
                [("let (_before, left) = arrived.split_at(start);", "let (_before, left) = arrived.split_at(0);")]),
    "greets": ("受け取る前に、頼まれていない 1 byte を送る。",
               [("    loop {\n        let answer = stream.read(LIMIT)", "    stream.write(&[33], LIMIT).await;\n    loop {\n        let answer = stream.read(LIMIT)")]),
    "reads_ahead": ("受け取ったものを返さずに、次を読む。", [("        let answer = stream.read(LIMIT).await;", "        stream.read(LIMIT).await;\n        let answer = stream.read(LIMIT).await;")]),
    "hangs_up": ("1 回返しただけで、相手が続けて送るかもしれないのに閉じる。",
                 [("            start += count;\n        }\n", "            start += count;\n        }\n        return stream;\n")]),
    "waits_long": ("決めた 10 秒ではなく、1 時間まで待つ。", [("Limit::Each(10)", "Limit::Each(3600)")]),
}
WEB = {
    "impatient": ("リクエストがそろう前に応答する。", [("while size < MOST && !is_ready(place.split_at(size).0)", "while size < 1 && !is_ready(place.split_at(size).0)")]),
    "keeps_talking": ("閉じると伝えたのに、次のリクエストを待つ。", [("respond(stays, request)", "respond(false, request)")]),
    "ignores_rest": ("届いたものの前半だけを見て、続けてよいかを決める。余分に届いていても続け、次のリクエストの始まりを取り違える。",
                     [("stays = may_stay(request, ", "stays = may_stay(request.split_at(size / 2).0, ")]),
    "wrong_request": ("届いたものとは別のものに応答する。", [("respond(stays, request)", "respond(stays, &[])")]),
    "repeats_response": ("応答を 2 回送る。2 つ目は、次のリクエストへの応答に見えてしまう。",
                         [("None => send(&mut stream, respond(stays, request)).await,", "None => {\n                        send(&mut stream, respond(stays, request)).await;\n                        send(&mut stream, respond(stays, request)).await\n                    }")]),
    "skips": ("実際に書けた数より 1 byte 多く進める。応答が 1 byte 抜ける。", [("start += count;", "start += count + 1;")]),
    "misplaces": ("2 回目以降に届いたものを、先頭に上書きする。", [("keep(place, size, ", "keep(place, 0, ")]),
    "pretends_whole": ("相手が途中で閉じたのに、リクエストがそろったことにして応答する。",
                       [("{ Received::Late(size) } else { Received::Gone }", "{ Received::Late(size) } else { Received::Whole(size, heard) }")]),
    "hangs_up": ("続けると伝えたら閉じ、閉じると伝えたら続ける。", [("if !is_sent || !stays {", "if !is_sent || stays {")]),
    "late_with_body": ("届いた分を見ずに 408 を返す。HEAD にも本文を付けてしまう。", [("late_answer(input.split_at(size).0)", "late_answer(input.split_at(0).0)")]),
    "waits_long": ("決めた 10 秒ではなく、1 時間まで待つ。", [("Limit::Total(10)", "Limit::Total(3600)")]),
    "drips": ("1 回の読み書きごとに 10 秒を計り直す。9 秒に 1 byte ずつ送る相手を、いつまでも切れない。", [("Limit::Total(10)", "Limit::Each(10)")]),
    "waits_idle": ("次のリクエストを、10 秒ではなく 1 時間まで待つ。", [("Limit::Each(10)", "Limit::Each(3600)")]),
    "shares_time": ("最初の bytes を待つ時間も、受信の時間に含める。", [("Limit::Each(10)", "Limit::Total(10)")]),
    "mixes_limits": ("待つ時間の上限と、受信全体の上限を取り違える。途中まで届いたあとは、1 回の読み取りごとに計り直してしまう。", [("if size == 0 { IDLE } else { LIMIT }", "if size == 0 { LIMIT } else { IDLE }")]),
    "never_enough": ("1000 個に応答しても、まだ続ける。", [("served + 1 < MOST_REQUESTS && ", "")]),
    "miscounts": ("応答した数を数えない。", [("served += 1;", "served += 0;")]),
    "never_old": ("受け付けてから 1 時間を超えても、まだ続ける。", [(" && !is_past(LIFETIME, opened, heard)", "")]),
    "forgets_age": ("リクエストが届いた時刻ではなく、受け付けた時刻で、接続の長さを計る。いつも 0 秒になる。", [("served, opened, heard)", "served, opened, opened)")]),
    "leaks_file": ("読み終えた file を閉じ忘れる。", [("    stream.close_file(opened.file).await;\n    Some(count)", "    Some(count)")]),
    "leaks_on_end": ("file の終わりまで読んだときに、閉じ忘れる。", [("            stream.close_file(opened.file).await;\n            return", "            return")]),
    "closes_twice": ("file を 2 回閉じる。2 回目は、ほかの接続を閉じてしまうかもしれない。",
                     [("    stream.close_file(opened.file).await;\n    Some(count)", "    stream.close_file(opened.file).await;\n    stream.close_file(opened.file).await;\n    Some(count)")]),
    "other_descriptor": ("開いた file とは別の file descriptor を読む。", [("stream.load(opened.file, ", "stream.load(0, ")]),
    "trusts_short_read": ("1 回の読み取りが頼んだ長さより短ければ、終わりだとみなす。途中で切れた file を、全体として返す。",
                          [("if answer.is_failed || answer.count == 0 {", "if answer.is_failed || answer.count < SIZE {")]),
    "hides_file_error": ("途中で読めなくなった file を、そこまでで全体だとして返す。", [("if answer.is_failed { None } else { Some(count) }", "Some(count)")]),
    "any_path": ("`public/` を付けずに、頼まれた名前をそのまま開く。", [('b"public/"', 'b""')]),
    "wrong_file": ("頼まれた名前ではなく、いつも同じ file を開く。", [("append(&mut path, size, name)", 'append(&mut path, size, b"hello.html")')]),
    "head_with_body": ("HEAD に本文を付ける。次の応答の始まりを取り違えさせる。", [("&*contents, found, with_body)", "&*contents, found, true)")]),
    "ignores_file": ("file を読めたのに、見つからなかったことにして 404 を返す。", [("&*contents, found, with_body)", "&*contents, None, with_body)")]),
}

TASKS = {
    "keeps_finished": ("終わったものも slot に戻す。次に進めると panic する。", [("        true\n    }", "        self.slots[number] = Some(running);\n        true\n    }")]),
    "advances_twice": ("1 回の番で 2 度進める。1 度目で終わっていると panic する。",
                       [("        if F::poll(running.as_mut(), &mut context).is_pending() {", "        let _ = F::poll(running.as_mut(), &mut context);\n        if F::poll(running.as_mut(), &mut context).is_pending() {")]),
}

LISTENING = {
    "forgets_listener": ("待ち受ける socket を登録し直すつもりで、登録を消す。そのあとに来た client に気づかなくなる。",
                         [("linux::epoll_ctl_mod(self.epoll, 3, self.listener.descriptor(), Some(&ARRIVALS))", "linux::epoll_ctl_del(self.epoll, 2, self.listener.descriptor())")]),
    "forgets_sigterm": ("SIGINT しか受け取らない。SIGTERM は止めたままなので、届いても何も起きない。", [("[2, 64, 0, 0, 0, 0, 0, 0]", "[2, 0, 0, 0, 0, 0, 0, 0]")]),
    "accepts_blocking": ("SOCK_NONBLOCK を付けずに受け付ける。1 本が黙ると、全部が止まる。", [("const ACCEPT_FLAGS: u32 = 0x80800;", "const ACCEPT_FLAGS: u32 = 0x80000;")]),
    "keeps_listening": ("終わるように頼まれたとき、読む側ではなく書く側を閉じる。新しい接続が来続ける。", [("self.listener.shutdown(Shutdown::Read)", "self.listener.shutdown(Shutdown::Write)")]),
}


def home(source):
    """写す元のフォルダー。実行ファイルは servers/、ライブラリは parts/ にある。"""
    return next(ROOT / group / source for group in ("servers", "parts") if (ROOT / group / source).is_dir())


def made(source, short, why, changes):
    name = f"{source}_{short}"
    files = {}
    for file in sorted(home(source).rglob("*")):
        if not file.is_file():
            continue
        text = file.read_text().replace(f"Rattle.{source}.", f"Rattle.{name}.").replace(f'name = "{source}"', f'name = "{name}"')
        if file.name in ("main.rt", "lib.rt"):
            for old, new in changes:
                assert text.count(old) == 1, f"{name}: 壊す場所が 1 つに決まらない（{text.count(old)} か所）: {old}"
                text = text.replace(old, new)
            text = f"//! わざと壊した版: {why}\n//! 拒否されるのが正しい。\n//!\n" + text
        files[ROOT / "broken" / name / file.relative_to(home(source))] = text
    return files


SOURCES = {"driver": DRIVER, "server": SERVER, "echo": ECHO, "web": WEB, "tasks": TASKS, "listening": LISTENING}
files = {}
for source, table in SOURCES.items():
    for short, (why, changes) in table.items():
        files |= made(source, short, why, changes)
# 前に作った版の残り。残しておくと、壊した場所ではなく、その file のせいで拒否されてしまう
extra = [path for source in SOURCES for path in (ROOT / "broken").glob(f"{source}_*/**/*") if path.is_file() and path not in files]
if ONLY_CHECK:
    old = [str(path.relative_to(ROOT)) for path, text in files.items() if not path.exists() or path.read_text() != text]
    old += [str(path.relative_to(ROOT)) for path in extra]
    if old:
        sys.exit(f"broken/ が古い（{len(old)} 件。{old[0]} など）。runtime/make_broken.py で作り直す")
    sys.exit()
for path in extra:
    path.unlink()
for path, text in files.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
print("作り直した: " + "、".join(f"{source} {len(table)} 件" for source, table in SOURCES.items()))
