#!/usr/bin/env python3
"""servers/ と parts/ の crate を写し、コードを数行だけ壊した版を broken/ に作り直す。

元を変えたら実行し、../check.sh httpd で、すべて拒否されることを確かめる。
`--check` を付けると、何も書き換えず、broken/ が今の元から作ったものと同じかどうかだけを調べる（check.sh が呼ぶ）。

壊すときは、分岐や変数の形をなるべく残す。形が変わると、証明に出てくる名前が消えたことだけを理由に
拒否されてしまい、壊したことが見つかったのかどうか分からない。理由は broken/results.md で確かめる。
仕様（specs/）は変えない。証明（proofs/）も、クレート名と、目標の名前が変わった所のほかは変えない。
"""
import filecmp
import pathlib
import re
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
ONLY_CHECK = sys.argv[1:] == ["--check"]
TARGET = pathlib.Path(tempfile.mkdtemp()) if ONLY_CHECK else ROOT / "broken"

# 名前: (説明, 元の文, 壊した文[, 外す証明])
# 呼び出しそのものを消すときは、それを名指しする証明を外す。すると、示せなくなった約束が log に残る。
REQUEST = {
    # ---- 1 行目
    "query_space": ("request targetに空白を許す。`GET /a b HTTP/1.1` を、ほかのソフトと違う読み方をしてしまう。",
                    "33 <= byte && byte <= 126", "32 <= byte && byte <= 126"),
    "control_bytes": ("request targetに NUL などの制御文字を許す。", "!(33 <= byte && byte <= 126)", "!(byte <= 126)"),
    "no_version": ("HTTP/1.1 で終わることを確かめない。", "rest.starts_with(&AFTER_TARGET)", "rest.len() >= 10"),
    "empty_method": ("空のメソッドを通す。", "    bytes.len() > 0\n}\n\n/// `/` で始まり", "    true\n}\n\n/// `/` で始まり"),
    "refuses_dash": ("正しい `-` 入りのメソッドを断る。厳しすぎるのも、文法との食い違いである。", " || byte == 45) {", ") {"),
    "out_of_bounds": ("空かどうかを確かめずに先頭を見る。空のrequest targetでパニックする。",
                      "bytes.len() > 0 && bytes[0] == 47", "bytes[0] == 47"),
    "swapped": ("メソッドとrequest targetを取り違える。", "Request { method: line.method, target: line.target, size }",
                "Request { method: line.target, target: line.method, size }"),
    # ---- ヘッダー
    "two_hosts": ("`Host` が 2 つ以上あっても通す。どちらを信じるかが、ソフトによって変わってしまう。",
                  "if is_host_line && (host || !is_host(header.value)) {", "if is_host_line && !is_host(header.value) {"),
    "no_host": ("`Host` がなくても通す。", "    if !host {\n        return None;\n    }\n", ""),
    "any_host_value": ("`Host` の値を確かめない。",
                       "if is_host_line && (host || !is_host(header.value)) {", "if is_host_line && host {"),
    "exact_case": ("ヘッダーの名前の大文字と小文字を区別する。`host:` を数え落とす。",
                   "if lower(one[at]) != lower(other[at]) {", "if one[at] != other[at] {"),
    "space_in_name": ("名前に空白を許す。`Content-Length : 5` を、別の名前のヘッダーとして通してしまう。",
                      "|| byte == 33\n        || (35 <=", "|| byte == 33\n        || byte == 32\n        || (35 <="),
    "zero_in_value": ("値に NUL を許す。", "if !(byte == 9 ||", "if !(byte == 9 || byte == 0 ||"),
    "line_feed_only": ("行末の CR がなくても通す。", " && value.len() + 1 == rest.len()", ""),
    "unfinished": ("空行の前で途切れていても通す。", "if row.len() == rest.len() {\n            return None;",
                   "if row.len() == rest.len() {\n            return finish(host, length, used);"),
    "skips_bad_row": ("形の崩れた行を、断らずに読み飛ばす。",
                      "let Some(header) = parse_header(row) else {\n            return None;",
                      "let Some(header) = parse_header(row) else {\n            used += row.len() + 1;\n"
                      "            rest = after(10, rest);\n            continue;"),
    # ---- 本文の長さ
    "two_lengths": ("2 つめの `Content-Length` を無視する。本文の終わりが、ソフトによって変わってしまう。",
                    "Some(_) => None,", "Some(_) => Some((host, length)),"),
    "chunked": ("`Transfer-Encoding` を見逃す。`Content-Length` と併用されると、終わりの位置を取り違える。",
                "    if same_name(header.name, &TRANSFER_ENCODING) {\n        return None;\n    }\n", ""),
    "overflow": ("数の上限を確かめない。長い数で桁があふれる。",
                 "        if number > LARGEST {\n            return None;\n        }\n", ""),
    "forgets_body": ("全体の長さに、本文を足し忘れる。", "Some(length) => Some(used + length),", "Some(_) => Some(used),"),
    # ---- `Connection`
    "ignores_close": ("`Connection` に何が書いてあっても、続けてよいとみなす。",
                      "!same_name(header.name, &CONNECTION) || same_name(word(header.value), &KEEP_ALIVE)", "true"),
    "first_row_only": ("`Connection` を、最初のヘッダーでしか探さない。",
                       "                if !allows_next(header) {\n                    return false;\n                }\n",
                       "                if !allows_next(header) {\n                    return false;\n                }\n"
                       "                if line.target.len() < more.len() {\n                    return true;\n                }\n"),
    # ---- `If-None-Match`
    "tag_by_prefix": ("印の先頭が合っていれば、同じ印とみなす。", "    bare == tag\n", "    tag.starts_with(bare)\n"),
    "first_tag_only": ("`,` で並んだ印の、最初の 1 つしか見ない。", "if item.len() == rest.len() {", "if item.len() <= rest.len() {"),
    "star_among_tags": ("ほかの印と並んだ `*` も、「何でもよい」と読む。`\"a,*,b\"` という 1 つの印を取り違える。",
                        "    bare == tag\n", '    bare == tag || it == b"*"\n'),
    "refuses_weak": ("`W/` の付いた印を、別の印とみなす。", 'if weak && it.starts_with(b"W/") {', 'if weak && it.starts_with(b"w/") {'),
    "if_match_takes_weak": ("`If-Match` でも `W/` を外して比べる。中身が同じとは限らない印で、範囲の続きを渡してしまう。",
                            'if weak && it.starts_with(b"W/") {', 'if it.starts_with(b"W/") {'),
    "if_match_as_none": ("`If-Match` がなくても、求める印が違うとみなす。", "Some(found) => !found,\n        None => false,", "Some(found) => !found,\n        None => true,"),
    "last_row_only": ("`If-None-Match` がいくつかの行に分かれていると、最後の 1 行しか見ない。",
                      "found = noted(name, weak, tag, found, header);", "found = noted(name, weak, tag, None, header);"),
    # ---- `Range`
    "reversed_range": ("`bytes=5-4` のような、終わりが始まりより前にある範囲を通す。", "if from <= to {", "if from <= to + 1 {"),
    "any_unit": ("`bytes` ではない単位の範囲を、byte の範囲として読む。", 'same_name(before(61, it), b"bytes")', "before(61, it).len() > 0"),
    "ignores_if_range": ("`If-Range` の印を比べない。file が変わったあとも続きだけを送り、client の手元で古い前半と新しい後半がつながる。",
                         "Some(Some(value)) => word(value) == tag,", "Some(Some(value)) => word(value).len() > 0,"),
    "first_of_two": ("`Range` が 2 つあるときに、断らずに後のほうを信じる。", "if found.is_some() {", "if found.is_some() && name.len() == 0 {"),
}

FILES = {
    # ---- 名前
    "slash_in_name": ("名前に `/` を許す。`/a/../../secret` のような path を開きにいく。",
                      "        || byte == 46\n        || byte == 32", "        || byte == 46\n        || byte == 47\n        || byte == 32"),
    "hidden_files": ("`.` で始まる名前を、断らずに通す。`.env` などが読める。",
                     "name[0] == 46 {\n        return false;", "name[0] == 46 {\n        return name.len() > 0;"),
    # ---- 開き方
    "follows_symlinks": ("RESOLVE_NO_SYMLINKS を付けない。途中の symlink をたどる。", "0, 14, 0,", "0, 10, 0,"),
    "not_beneath": ("RESOLVE_BENEATH を付けない。起点の外へ出られる。", "0, 14, 0,", "0, 6, 0,"),
    "blocks": ("O_NONBLOCK を付けない。`public/` に FIFO があると、open から戻らず全体が止まる。",
               "[0, 0x09, 0x0a,", "[0, 0x01, 0x0a,"),
    # ---- 読む、閉じる
    "closes_file_twice": ("file を 2 回閉じる。その間に同じ番号が使い回されると、別のものを閉じてしまう。",
                          "    unsafe { linux::close(file) };\n",
                          "    unsafe { linux::close(file) };\n    unsafe { linux::close(file) };\n"),
    "leaks_on_error": ("読み取りに失敗したときだけ、file を閉じ忘れる。",
                       "    unsafe { linux::close(file) };\n",
                       "    if found.is_none() {\n        return None;\n    }\n    unsafe { linux::close(file) };\n"),
    "hides_error": ("読み取りの途中で失敗したのに、そこまでを全体として返す。", "Err(_) => return None,", "Err(_) => return Some(count),"),
    "swaps_close": ("閉じるときに黙っていて、続けるときに「閉じる」と伝える。",
                    "    if stays {\n        b\"\\r\\nCache-Control: no-store", "    if !stays {\n        b\"\\r\\nCache-Control: no-store"),
    "trusts_short_read": ("read が頼んだ長さより短く返っただけで、file の終わりだとみなす。",
                          "            Ok(added) => count += added,\n",
                          "            Ok(added) => {\n                count += added;\n"
                          "                if count < contents.len() {\n                    return Some(count);\n"
                          "                }\n            }\n"),
    # ---- 応答
    "wrong_length": ("ちょうど 1000 byte のとき、`Content-Length` が `000` になる。",
                     "} else if number < 1000 {", "} else if number <= 1000 {"),
    "guesses_html": ("知らない拡張子を HTML として返す。置いただけの file が、ブラウザで実行される。",
                     'b"application/octet-stream"', 'b"text/html; charset=utf-8"'),
    # ---- 印（ETag）
    "short_tag": ("印の数の、いちばん上の桁を書かない。", "    while at > 0 {\n        at -= 1;\n        digits[at]", "    while at > 1 {\n        at -= 1;\n        digits[at]"),
    "swaps_times": ("印の中で、秒とナノ秒を入れ替える。",
                    "append_hex(place, count, seconds);\n    let count = append_hex(place, count, nanoseconds);",
                    "append_hex(place, count, nanoseconds);\n    let count = append_hex(place, count, seconds);"),
    "keeps_without_asking": ("印を付けた応答を、確かめずに 1 時間使ってよいと伝える。file を変えても、古いものが見え続ける。",
                             'b"\\r\\nCache-Control: no-cache', 'b"\\r\\nCache-Control: max-age=3600'),
    "unmodified_as_ok": ("304 を 200 として返す。client は、空の本文を file の中身だと思う。",
                               'b"HTTP/1.1 304 Not Modified"', 'b"HTTP/1.1 200 OK"'),
    # ---- 一部だけを返す
    "drops_last_byte": ("範囲の終わりの byte を含めない。つなぐと、継ぎ目ごとに 1 byte 欠ける。", "{ last + 1 } else { size }", "{ last } else { size }"),
    "sends_from_start": ("どこから頼まれても、file の先頭から送る。", "contents.split_at(start).1.split_at(stop - start).0", "contents.split_at(0).1.split_at(stop - start).0"),
    "misplaces_part": ("`Content-Range` の終わりを 1 つ大きく書く。", "append_decimal(page, count, stop - 1)", "append_decimal(page, count, stop)"),
    "partial_as_whole": ("一部だけなのに 200 で返す。client は、それが file の全体だと思う。", "append_start(page, &PARTIAL,", "append_start(page, &PLAIN,"),
    "whole_length": ("一部だけなのに、`Content-Length` に全体の大きさを書く。", "&PARTIAL, name, stop - start)", "&PARTIAL, name, contents.len())"),
}

ANSWERS = {
    "early": ("空行ではなく、最初の改行だけで読み終えたことにして応答する。",
              "if rest.starts_with(&pages::END) {", 'if rest.starts_with(b"\\r\\n") {'),
    "ignores_body": ("本文が届くのを待たずに応答する。", "request.size > LIMIT || request.size <= input.len()", "true"),
    "waits_for_large": ("大きすぎて断ると決まっているのに、本文を待ち続ける。",
                        "request.size > LIMIT || request.size <= input.len()", "request.size <= input.len()"),
    "any_method": ("メソッドを確かめず、POST などにもページを返す。",
                   "if same(method, &pages::GET) {\n        page\n    } else if stays {", "if method.len() > 0 {\n        page\n    } else if stays {"),
    "keeps_query": ("request targetから `?` 以降を切り離さない。`/health?x=1` が 404 になる。",
                    "decoded(before(63, request.target), &mut place)", "decoded(request.target, &mut place)"),
    "head_with_body": ("HEAD にも本文を付ける。keep-alive なら、次の応答の先頭と取り違えられる。",
                       "head_of(full_reply(stays, size, &pages::GET, path))", "full_reply(stays, size, &pages::GET, path)"),
    "head_cut_short": ("HEAD の応答から、ヘッダーの終わりを示す空行まで削る。",
                       "return page.split_at(count + 4).0;", "return page.split_at(count + 2).0;"),
    "any_name": ("名前を確かめずに開く。", "if is_file_name(name) {", "if name.len() > 0 {"),
    "file_for_post": ("POST などにも file の中身を返す。",
                      "named(path, false)\n    } else {\n        None", "named(path, false)\n    } else {\n        named(path, true)"),
    "file_head_body": ("HEAD にも file の中身を付ける。", "named(path, false)", "named(path, true)"),
    "hides_health": ("`public/health` という file が、組み込みの `/health` を隠す。",
                     "request.size > LIMIT || same(path, &pages::AT_HEALTH)", "request.size > LIMIT"),
    "cuts_large_file": ("大きすぎる file を、途中までで 200 として返す。", "if count < LARGEST {", "if count <= LARGEST {"),
    "whole_buffer": ("読んだ長さではなく、buffer 全体を返す。", "contents.split_at(count).0", "contents"),
    "no_limit": ("大きすぎるリクエストを、普通に処理してしまう。",
                 "if size > LIMIT { &pages::CONTENT_TOO_LARGE } else { route(stays, method, path) }", "route(stays, method, path)"),
    # ---- `%` の復号
    "raw_path": ("ページを選ぶときだけ、復号する前の path を見る。`/%68ealth` が、file とページとで違うものを指す。",
                 "decoded(before(63, request.target), &mut place)", "before(63, request.target)"),
    "cuts_at_percent": ("復号できない `%` があると、その手前までを path とみなす。`/a.css%zz` が `a.css` になる。",
                        "                return &[];\n            };\n            byte = it;", "                return place.split_at(count).0;\n            };\n            byte = it;"),
    "eats_two": ("`%xx` を 2 文字と数える。最後の 1 文字が、名前に残る。", "            used = 3;", "            used = 2;"),
    "wrong_hex": ("16 進の数字として、`g` から `z` も受け付ける。", "97 <= byte && byte <= 102", "97 <= byte && byte <= 122"),
    "forgets_high": ("上の桁を 16 倍し忘れる。", "Some(high * 16 + low)", "Some(high + low)"),
    # ---- 同じ接続で続けてよいか
    "stays_with_rest": ("余分に届いているのに、続けてよいことにする。読み捨てた分を client は次のリクエストだと思っているので、応答が来ない。",
                        "request.size == input.len() && stays_open(input)", "request.size <= input.len() && stays_open(input)"),
    "stays_anyway": ("client が `Connection: close` と言っているのに、続けてよいことにする。",
                     "request.size == input.len() && stays_open(input)", "request.size == input.len()"),
    "forgets_to_say": ("閉じるつもりなのに、404 の応答でそれを伝えない。", "    } else if stays {\n        &pages::NOT_FOUND_STAYS", "    } else if true {\n        &pages::NOT_FOUND_STAYS"),
}

CLOCK = {
    "long_time_limit": ("10 秒のはずが 100 秒まで待つ。", "now - started >= 10", "now - started >= 100"),
    "trusts_broken_clock": ("時計が読めなかったとき、時間内だとみなす。",
                            "let Some(now) = now else {\n        return true;", "let Some(now) = now else {\n        return false;"),
    "wall_clock": ("CLOCK_MONOTONIC ではなく、後戻りすることのある CLOCK_REALTIME で計る。",
                   "clock_gettime(1, ", "clock_gettime(0, "),
}

LISTENER = {
    "closes_twice": ("同じ file descriptor を 2 回閉じる。", "        unsafe { linux::close(descriptor) };\n",
                     "        unsafe { linux::close(descriptor) };\n        unsafe { linux::close(descriptor) };\n"),
    "leaks_fd": ("`close` が、値を捨てるだけでシステムコールを呼ばない。型の検査では見つからない。",
                 "let Connection { descriptor } = self;\n        unsafe { linux::close(descriptor) };",
                 "let Connection { descriptor: _ } = self;"),
    "no_deadline": ("timeout として 0 を渡す。Linux では「無期限」の意味になり、何も送らない client が 1 つあるだけで全体が止まる。",
                    "const FIVE_SECONDS: [u8; 16] = [5,", "const FIVE_SECONDS: [u8; 16] = [0,"),
    "reads_on": ("もう足りているのに、バッファーがいっぱいになるまで読み続ける。",
                 "count == buffer.len() || is_ready(input)", "count == buffer.len()"),
    "no_time_limit": ("読んだ時計を使わず、始めの時刻どうしを比べる。決して時間切れにならず、少しずつ送る client がいつまでも居座れる。",
                      "if is_late(started, now) {\n                return Some(None);",
                      "if is_late(started, started) {\n                return Some(None);"),
    "silent_timeout": ("時間切れのとき、408 を返さずに閉じる。",
                       "return Some(None);", "return None;"),
    "send_no_time_limit": ("送信で、始めの時刻どうしを比べる。少しずつ受け取る client が、いつまでも居座れる。",
                           "if is_late(started, now) {\n                return;",
                           "if is_late(started, started) {\n                return;"),
    "send_starts_over": ("write が途中までしか受け取らなかったとき、続きではなく先頭から送り直す。",
                         "let rest = response.split_at(count).1;", "let rest = response.split_at(0).1;"),
    "send_gives_up": ("write が 1 回で全部を受け取らなければ、時間があっても残りを送らずに閉じる。",
                      "            count += added;\n        }\n",
                      "            count += added;\n            if count < response.len() {\n                return;\n            }\n        }\n"),
}

CONNECTION = {
    # ---- 待ちと終わりの見分け
    "waits_after_error": ("write の EAGAIN とほかのエラーを取り違える。切断なのに待ち続ける。epoll はもう何も知らせない。",
                            "match io::write(self.descriptor, rest) {\n            Ok(0) => return Step::Over,\n            Ok(added) => added,\n"
                            "            Err(error) => return if error.0 == BLOCKED { Step::Wait } else { Step::Over },",
                            "match io::write(self.descriptor, rest) {\n            Ok(0) => return Step::Over,\n            Ok(added) => added,\n"
                            "            Err(error) => return if error.0 == BLOCKED { Step::Over } else { Step::Wait },"),
    "closes_when_blocked": ("read の EAGAIN とほかのエラーを取り違える。まだ届いていないだけなのに、終わったことにして閉じる。",
                            "match io::read(self.descriptor, free) {\n            Ok(0) => return Step::Over,\n            Ok(added) => added,\n"
                            "            Err(error) => return if error.0 == BLOCKED { Step::Wait } else { Step::Over },",
                            "match io::read(self.descriptor, free) {\n            Ok(0) => return Step::Over,\n            Ok(added) => added,\n"
                            "            Err(error) => return if error.0 == BLOCKED { Step::Over } else { Step::Wait },"),
    "reports_wait_as_over": ("待ちになったのに、会話が終わったと報告する。", "Step::Wait => return !(crowded && self.is_idle()),", "Step::Wait => return crowded && self.is_idle(),"),
    "waits_after_end": ("client が切断したのに、待ちになったことにする。epoll はもう何も知らせないので、slot が時間切れまで埋まる。",
                        "match io::read(self.descriptor, free) {\n            Ok(0) => return Step::Over,",
                        "match io::read(self.descriptor, free) {\n            Ok(0) => return Step::Wait,"),
    "waits_before_writing": ("時間切れの応答を用意しただけで、一度も書かずに待つ。書けるのに眠ってしまう。",
                             "            self.reply(size, false);\n            return Step::Again;", "            self.reply(size, false);\n            return Step::Wait;"),
    "keeps_not_trying": ("送信に移っても、読み書きしない回のまま進める。やはり一度も書かずに待つ。",
                         "            may_try = true;\n", ""),
    # ---- 時間切れ
    "no_time_limit": ("受信で、始めの時刻どうしを比べる。決して時間切れにならない。",
                      "if is_late(self.started, now) {\n            // 次", "if is_late(self.started, self.started) {\n            // 次"),
    "send_no_time_limit": ("送信で、始めの時刻どうしを比べる。",
                           "if is_late(self.started, now) {\n            return Step::Over;", "if is_late(self.started, self.started) {\n            return Step::Over;"),
    "keeps_old_clock": ("送信に移るときに時計を計り直さない。受信に 9 秒かかると、送信には 1 秒しか残らない。",
                        "        self.started = seconds();\n        self.sending = true;", "        self.sending = true;"),
    # ---- 途中経過
    "keeps_old_count": ("新しい接続を始めるときに、読んだ長さを 0 に戻さない。前の client が送ったものを、今の client の入力として扱う。",
                        "        self.sending = false;\n        self.count = 0;", "        self.sending = false;"),
    "sends_whole_page": ("応答の長さではなく、page 全体を送る。前の接続への応答の残りが漏れる。",
                         "        self.size = size;", "        self.size = PAGE;"),
    "sends_from_start": ("続きを書くとき、先頭から送り直す。", ".split_at(self.size).0.split_at(self.count).1", ".split_at(self.size).0.split_at(0).1"),
    "send_gives_up": ("write が 1 回で全部を受け取らなければ、残りを送らずに終える。",
                      "        self.count += added;\n        Step::Again\n    }\n\n    /// 次の",
                      "        self.count += added;\n        Step::Over\n    }\n\n    /// 次の"),
    # ---- アクセスログ
    "logs_too_little": ("応答を全部書いても、ログには最初の 1 文字しか残さない。", "place.split_at(size).0", "place.split_at(1).0"),
    "logs_twice": ("1 つのリクエストを 2 行書く。", "            self.note();\n", "            self.note();\n            self.note();\n"),
    "logs_to_client": ("ログを、stdout ではなく client へ送る。", "io::write(1, place", "io::write(self.descriptor, place"),
    "logs_nothing_asked": ("リクエストの長さを覚えない。ログの 1 行目が、いつも空になる。", "self.asked = self.count;", "self.asked = 0;"),
    "logs_error_as_whole": ("送信が時間切れになっても、送り終えたとしてログに残す。",
                            "        if is_late(self.started, now) {\n            return Step::Over;\n        }\n        if !ready {\n            return Step::Wait;\n        }\n        let rest",
                            "        if is_late(self.started, now) {\n            self.note();\n            return Step::Over;\n        }\n        if !ready {\n            return Step::Wait;\n        }\n        let rest"),
}

CONNECTION.update({
    # ---- 同じ接続で続ける
    "swaps_done": ("「閉じる」と伝えたのに続け、「続ける」と伝えたのに閉じる。", "if self.stays { Step::Done } else { Step::Over }", "if self.stays { Step::Over } else { Step::Done }"),
    "endless_requests": ("1 本の接続で、約束した 100 個を超えて答え続ける。",
                         "const REQUESTS: u8 = 100;", "const REQUESTS: u8 = 200;"),
    "stays_anyway": ("届いたものではなく、決まった文を見て判断する。余分に届いていても、`Connection: close` でも、続けると伝える。", "&& persists(input)", "&& persists(b\"GET / HTTP/1.1\\r\\nHost: a\\r\\n\\r\\n\")"),
    "answers_unasked": ("次のリクエストを待つ間の時間切れでも 408 を送る。client は、次に頼んだことへの応答だと思ってしまう。",
                        "if self.served > 0 && self.count == 0 {", "let served = self.count;\n            if served > 0 && self.count == 0 {"),
    "forgets_served": ("答えた数を数えない。次のリクエストを待つだけの接続が、始めたばかりに見える。", "self.start(self.descriptor, self.served + 1)", "self.start(self.descriptor, self.served)"),
    "never_yields": ("譲るように言われても、次のリクエストを待つだけの接続を残す。", "Step::Wait => return !(crowded && self.is_idle()),", "Step::Wait => {\n                    let crowded = false;\n                    return !(crowded && self.is_idle());\n                }"),
    "yields_busy": ("応答を送りかけの接続まで、遊んでいるとみなす。譲るときに、応答の途中で閉じてしまう。", "!self.sending && self.count == 0 && self.served > 0", "self.count == 0 && self.served > 0"),
})

JOURNAL = {
    "raw_newline": ("改行をそのまま書く。リクエストの中身で、偽の行を作れてしまう。", "if 32 <= byte && byte <= 126 {", "if (32 <= byte && byte <= 126) || byte == 10 {"),
    "raw_escape": ("下限を見ない。端末を操作する文字（ESC など）が、そのままログに入る。", "if 32 <= byte && byte <= 126 {", "if byte <= 126 {"),
    "no_newline": ("行の終わりに、改行ではなく空白を書く。", "place[end] = 10;", "place[end] = 32;"),
    "whole_request": ("1 行目だけでなく、ヘッダーまで書く。Cookie などがログに残る。", "front(before(13, request), 200)", "front(before(0, request), 200)"),
    "wrong_status": ("応答の 10 文字目ではなく、9 文字目から status を取る。", "back(response, 9)", "back(response, 8)"),
}

EPOLL = {
    # ---- slot と file descriptor
    "leaks_fd": ("会話が終わっても閉じずに、slot だけを空ける。",
                 "        unsafe { linux::close(slot.connection.descriptor()) };\n", "", ["turn-close-always", "turn-returns"]),
    "keeps_closed_slot": ("閉じたあと、slot を空けない。閉じた番号を使い続け、もう 1 回閉じることにもなる。",
                          "        slot.is_open = false;\n", "        slot.is_open = true;\n"),
    "closes_waiting": ("待ちになった接続も閉じる。", "        slot.is_open = false;\n    }\n",
                       "        slot.is_open = false;\n    } else {\n        unsafe { linux::close(slot.connection.descriptor()) };\n    }\n"),
    "reuses_open_slot": ("これから使う slot ではなく、slot 0 が空いているかを見て受け付ける。使用中の slot を上書きし、前の接続は閉じられないまま忘れられる。",
                         "if trying && !slots[number].is_open {", "if trying && !slots[0].is_open {"),
    "forgets_to_open": ("待ちになった接続を、slot に記録しない。", "            slot.is_open = true;\n            return Arrival::One;", "            return Arrival::One;"),
    "drives_empty_slot": ("空いた slot も進めようとする。閉じたあとの番号で読み書きする。",
                          "    if !slot.is_open {\n        return;", "    if !slot.is_open {\n        slot.connection.drive(ready, crowded);\n        return;"),
    "closes_listener": ("登録できなかった接続ではなく、待ち受け用の socket を閉じる。", "linux::close(client)", "linux::close(listener)"),
    # ---- epoll への登録
    "wrong_number": ("どの接続も、slot 0 の目印で登録する。自分の番が来たことに気づけない。", "128, number, 0", "128, 0, 0"),
    "ignores_registration": ("epoll に登録できなかった接続とも、会話を始める。",
                             "            return Arrival::One;\n        }\n    }\n",
                             "            return Arrival::One;\n        }\n    } else {\n        slot.connection.start(client, 0);\n    }\n"),
    "blocking_accept": ("SOCK_NONBLOCK を付けずに受け付ける。1 つの read が待たされると、全体が止まる。",
                        "linux::accept4_no_address(listener, 0, 0, 0x80800)", "linux::accept4_no_address(listener, 0, 0, 0x80000)"),
    # ---- 知らせへの応じ方
    "ignores_news": ("知らせのあった slot は進めずに眠り、知らせのない slot だけを進める。その client には応答が来ない。",
                     "turn(&mut slots[number], news.ready[number], stopping || crowded && trying);", "turn(&mut slots[number], !news.ready[number], stopping || crowded && trying);"),
    "misses_last_news": ("最後の知らせを読み落とす。", "if (index as isize) < count {", "if (index as isize) + 1 < count {"),
    "wrong_event_offset": ("知らせの目印を、違う場所から読む。", "events[index * EVENT + 4]", "events[index * EVENT]"),
    "swaps_news": ("隣の slot の知らせを見る。", "news.ready[number], stopping || crowded && trying);", "news.ready[SLOTS - 1 - number], stopping || crowded && trying);"),
    "ignores_arrival": ("新しい接続の知らせを、あべこべに読む。", "News { ready, arrived, called }", "News { ready, arrived: !arrived, called }"),
    "forgets_arrivals": ("slot が埋まっていて受け付けられなかった接続のことを、次の回には忘れる。", "        let crowded = pending;\n", "        let crowded = pending;\n        pending = false;\n"),
    "sleeps_with_free_slot": ("眠ってよいかの判断が、あべこべ。空いた slot と並んでいる接続があるのに、1 秒眠る。",
                              "let time = if again { 0 } else { 1000 };", "let time = if again { 1000 } else { 0 };"),
    "gives_up_accepting": ("accept が 1 回失敗したら、並んでいる接続のことを忘れる。", "                    Arrival::Refused => {\n", "                    Arrival::Refused => {\n                        pending = false;\n"),
    "stops_round": ("accept が失敗したら、その回を打ち切る。後ろの slot の知らせが消える。",
                    "                    Arrival::Refused => {\n                        trying = false;\n                        again = false;\n",
                    "                    Arrival::Refused => {\n                        again = false;\n                        break;\n",
                    ["main-loop-stopping-preserved", "main-is_queued-then-trying-always"]),
    "never_yields": ("待たせている接続があっても、遊んでいる接続に譲らせない。32 本の keep-alive で、ほかの client を締め出せる。",
                     "let crowded = pending;", "let crowded = false;"),
    "forgets_crowd": ("受け付けきれなかったことを、新しい知らせがあるかどうかと取り違える。", "let crowded = pending;", "let crowded = news.arrived;"),
    "never_checks": ("最後の slot を埋めたあと、まだ並んでいるかを確かめずに眠る。次の周で、誰も待っていないのに、遊んでいる接続を閉じる。",
                     "        if trying {\n            if is_queued", "        let trying = false;\n        if trying {\n            if is_queued"),
    "misreads_check": ("並んでいるかどうかを、あべこべに読む。待っている client を忘れて眠る。", "linux::poll(&mut entry, 1, 0) != 0", "linux::poll(&mut entry, 1, 0) == 0"),
    "trusts_failed_check": ("調べるのに失敗したときに、並んでいないとみなす。", "linux::poll(&mut entry, 1, 0) != 0", "linux::poll(&mut entry, 1, 0) > 0"),
    "checks_epoll": ("待ち受け用の socket ではなく、epoll の file descriptor を調べる。", "            if is_queued(listener)", "            if is_queued(epoll)"),
    "sleeps_long": ("1 秒ではなく 100 秒まで眠る。その間、時間切れを見に行かない。", "{ 0 } else { 1000 }", "{ 0 } else { 100000 }"),
    # ---- 終わり方
    "misses_call": ("signal の知らせを読み捨てる。頼まれても終わらない。", "News { ready, arrived, called }", "News { ready, arrived, called: false }"),
    "forgets_sigterm": ("SIGINT だけを受け取る。SIGTERM は block したまま、誰も読まない。", "&[2, 64, 0, 0, 0, 0, 0, 0]", "&[2, 0, 0, 0, 0, 0, 0, 0]"),
    "stops_uncalled": ("新しい接続の知らせを、終わるように頼まれたと取り違える。", "News { ready, arrived, called }", "News { ready, arrived, called: arrived }"),
    "keeps_accepting": ("待ち受けをやめたことを覚えない。そのあとも、受け付けようとする。", "            stopping = true;", "            stopping = false;"),
    "wrong_shutdown": ("SHUT_RD ではなく SHUT_WR を渡す。待ち受けは続いてしまう。", "linux::shutdown(listener, 0);", "linux::shutdown(listener, 1);"),
    "exits_early": ("処理中の接続を残して終わる。", "if stopping && is_empty(&slots) {", "if stopping {"),
    "misses_first_slot": ("最初の slot を見ずに、全部空いたとみなす。", "    for number in 0..SLOTS {\n        if slots[number].is_open {\n            return", "    for number in 1..SLOTS {\n        if slots[number].is_open {\n            return"),
    "waits_for_idle": ("終わるように頼まれても、遊んでいる接続が時間切れになるまで待つ。", "stopping || crowded && trying);", "{\n                let stopping = false;\n                stopping || crowded && trying\n            });"),
    "exits_as_failure": ("頼まれたとおりに終わったのに、失敗の終了 status を返す。", "if stopping && is_empty(&slots) {\n            return 0;", "if stopping && is_empty(&slots) {\n            return 1;"),
}

# 何か所も変えるもの。(説明, コードの置き換え, 証明の置き換え)
LISTENER_MANY = {
    "writes_listener": ("受け付けた file descriptor ではなく、待ち受け用の file descriptor へ書く。", [
        ("fn talk(&self)", "fn talk(&self, other: u32)"),
        ("fn send(&self,", "fn send(&self, other: u32,"),
        ("fn send_file(&self,", "fn send_file(&self, other: u32,"),
        ("self.send(response)", "self.send(other, response)"),
        ("self.send(&pages::REQUEST_TIMEOUT)", "self.send(other, &pages::REQUEST_TIMEOUT)"),
        ("self.send(respond(false, input))", "self.send(other, respond(false, input))"),
        ("self.send_file(input,", "self.send_file(other, input,"),
        ("io::write(self.descriptor, rest)", "io::write(other, rest)"),
        ("connection.talk();", "connection.talk(listener);"),
    ], []),
    "restarts_clock": ("read のたびに計り直す。1 バイトでも届き続ければ、時間切れにならない。", [
        ("let started = seconds();\n        let mut count = 0;\n        loop {",
         "let mut started = seconds();\n        let mut count = 0;\n        loop {"),
        ("            count += added;\n            let input", "            count += added;\n            started = now;\n            let input"),
    ], []),
    "send_restarts_clock": ("write のたびに計り直す。1 バイトでも受け取り続ければ、時間切れにならない。", [
        ("let started = seconds();\n        let mut count = 0;\n        while",
         "let mut started = seconds();\n        let mut count = 0;\n        while"),
        ("            count += added;\n        }\n", "            count += added;\n            started = now;\n        }\n"),
    ], []),
    "mixes": ("前の接続の入力への応答を、今の接続へ返す。", [
        ("fn talk(&self)", "fn talk(&self, previous: &'static [u8]) -> &'static [u8]"),
        ("receive(&mut buffer) else {\n            return;", "receive(&mut buffer) else {\n            return previous;"),
        ("self.send(&pages::REQUEST_TIMEOUT);\n            return;", "self.send(&pages::REQUEST_TIMEOUT);\n            return previous;"),
        ("self.send(respond(false, input));\n            return;", "self.send(previous);\n            return respond(false, input);"),
        ("self.send_file(input, name, with_body);", "self.send_file(input, name, with_body);\n        previous"),
        ("fn serve(listener: u32)", "fn serve(listener: u32, previous: &'static [u8]) -> &'static [u8]"),
        ("0x80000);\n    if answer < 0 {\n        return;", "0x80000);\n    if answer < 0 {\n        return previous;"),
        ("    if connection.limit() {\n        connection.talk();\n    }\n    connection.close();\n",
         "    let response = if connection.limit() { connection.talk(previous) } else { previous };\n"
         "    connection.close();\n    response\n"),
        ("    loop {\n        serve(listener);", "    let mut response: &'static [u8] = &pages::HOME;\n"
         "    loop {\n        response = serve(listener, response);"),
    ], [
        ("serve-talk-always", "serve-talk-response-always"),
        ("way.talk.", "way.talk-response."),
        ("main-loop-init", "main-loop-response-init"),
        ("main = record { loop = ", "main = record { loop-response = "),
    ]),
}

# std の File で接続と file を扱う版。約束は session をまたいで書いてある
WEB_FILE = {
    "forgets_listener": ("待ち受ける socket を登録し直すつもりで、登録を消す。そのあとに来た client に気づかなくなる。",
                         "linux::epoll_ctl_mod(epoll, 3, listener, Some(&ARRIVALS))", "linux::epoll_ctl_del(epoll, 2, listener)"),
    "follows_symlinks": ("O_NOFOLLOW を付けずに開く。`public/` の中の symlink から外の file を返してしまう。",
                         "const OPEN_FLAGS: u32 = 0xa0900;", "const OPEN_FLAGS: u32 = 0x80900;"),
    "writable": ("書き込める形で file を開く。", "const OPEN_FLAGS: u32 = 0xa0900;", "const OPEN_FLAGS: u32 = 0xa0902;"),
    "any_address": ("127.0.0.1 ではなく、すべての address で待ち受ける。",
                    "[2, 0, 70, 165, 127, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]", "[2, 0, 70, 165, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]"),
    "answers_early": ("リクエストの途中で相手が閉じても、そろったものとして応答する。",
                      "        if count == 0 {\n            return None;", "        if count == 0 {\n            return Some((size, false));"),
    "reads_after_ready": ("そろったかどうかを、届いた分ではなく空の列で調べる。そろったあとも読み続ける。",
                          "while size < MOST && !is_ready(place.split_at(size).0) {",
                          "while size < MOST && !is_ready(place.split_at(0).0) {"),
    "opens_unasked": ("頼まれていない file を開いて返す。", "let found = fetch(session, request, name, &mut tag);",
                      "let found = fetch(session, request, b\"hello.html\", &mut tag);"),
    "head_with_body": ("HEAD にも本文を返す。", "answer_file(stays, &mut *page, request, name, &tag, found, with_body)",
                       "answer_file(stays, &mut *page, request, name, &tag, found, true)"),
    "trusts_failed_read": ("読めなくなったところまでを、file の全体として返す。",
                           "            Err(_) => {\n                let _ = file.close();\n                return Found::Missing;",
                           "            Err(_) => {\n                let _ = file.close();\n                return Found::Read(contents, count);"),
    "cuts_large_file": ("上限より 1 byte 手前で読むのをやめ、途中までを全体として返す。",
                        "while count < LARGEST {", "while count < LARGEST - 1 {"),
    "sends_from_start": ("続きではなく、応答を最初から送り直す。", "let (_, rest) = response.split_at(start);",
                         "let (_, rest) = response.split_at(0);"),
    "claims_keep_alive": ("後ろに余分な byte があっても、client が閉じるよう頼んでも、接続を続けると伝える。",
                          "&& persists(request);", "&& persists(b\"GET / HTTP/1.1\\r\\nHost: a\\r\\n\\r\\n\");"),
    "says_close_then_stays": ("続けるのに「閉じる」と伝える。", "None => respond(stays, request),", "None => respond(false, request),"),
    "stays_after_cut": ("応答を送り終える前に時間切れになっても、次のリクエストを待つ。",
                        "            return false;\n        };\n        let (_, rest)", "            return true;\n        };\n        let (_, rest)"),
    "answers_silence": ("1 byte も届いていないのに、時間切れの 408 を送る。", "Some(true) if size > 0 =>", "Some(true) if size + 1 > 0 =>"),
    "retries_failed_read": ("接続からの read がどんな error でも、「まだ届いていない」とみなして読み続ける。",
                            "    error.raw_os_error() == Some(NOTHING_YET as i32)", "    error.raw_os_error() == Some(NOTHING_YET as i32) || true"),
    "accepts_blocking": ("SOCK_NONBLOCK を付けずに受け付ける。1 本の接続を待つ間、ほかの全部が止まる。",
                         "const ACCEPT_FLAGS: u32 = 0x80800;", "const ACCEPT_FLAGS: u32 = 0x80000;"),
    "long_time_limit": ("制限時間が 100 秒になっている。", "= 10_000_000_000;", "= 100_000_000_000;"),
    "ignores_clock": ("時計は読むが、どの時刻でも時間内とみなす。",
                      "Some(now.duration_since(started).as_nanos() >= limit)", "Some(false)"),
    "trusts_broken_clock": ("時計が読めなかったとき、時間内とみなす。", "        Err(_) => None,\n    }\n}\n\n/// リクエストを",
                            "        Err(_) => Some(false),\n    }\n}\n\n/// リクエストを"),
    "restarts_clock": ("始めの時刻ではなく、いま読んだ時刻から計る。毎回計り直すのと同じで、時間切れにならない。",
                       "now.duration_since(started).as_nanos() >= limit", "now.duration_since(now).as_nanos() >= limit"),
    "reads_when_late": ("時間内か時間切れかを取り違える。時間切れになってから読む。",
                        "            Some(false) => {}\n            Some(true) if size > 0 => return Some((size, true)),\n            Some(true) => return None,",
                        "            Some(true) => {}\n            Some(false) if size > 0 => return Some((size, true)),\n            Some(false) => return None,"),
    "forgets_late": ("時間切れになったリクエストを、そろったものとして扱う。",
                     "Some(true) if size > 0 => return Some((size, true)),", "Some(true) if size > 0 => return Some((size, false)),"),
    "lingers_long": ("残りを 200 秒まで読み捨てる。", "= 2_000_000_000;", "= 200_000_000_000;"),
    "drains_without_end": ("残りを 8 MiB より多く読み捨てる。", "const LEFTOVER: usize = 8 << 20;", "const LEFTOVER: usize = 9 << 20;"),
    "shuts_both": ("書き込み側だけでなく、読み込み側も閉じる。読み残しの扱いを kernel に任せてしまう。", "Shutdown::Write", "Shutdown::Both"),
    "shuts_after_cut": ("応答を送り終えていないのに書き込み側を閉じ、終わったように見せる。",
                        "        if !send(&mut connection, response, stays).await {\n            return;",
                        "        if !send(&mut connection, response, stays).await {\n            linger(&mut connection, &mut input).await;\n            return;"),
    "late_as_bad": ("時間切れのときに、408 ではなく 400 を返す。", "&pages::REQUEST_TIMEOUT", "&pages::BAD_REQUEST"),
    # ---- 印（ETag）と 304
    "always_unmodified": ("client が印を持っていると言っていなくても、304 を返す。client には見せるものがない。",
                          "if names_tag(request, tag) {",
                          'if names_tag(b"GET / HTTP/1.1\\r\\nHost: a\\r\\nIf-None-Match: *\\r\\n\\r\\n", tag) {'),
    "ignores_tag": ("client が同じ印を持っていても、毎回 200 で全部を送る。", "if names_tag(request, tag) {", 'if names_tag(b"", tag) {'),
    "rounds_time": ("更新時刻をマイクロ秒に丸めて印にする。短い間に 2 回書き換えると、古い中身のまま 304 になる。",
                    "status.mtime_nsec().cast_unsigned());", "status.mtime_nsec().cast_unsigned() / 1000 * 1000);"),
    "forgets_size": ("印に大きさを入れない。", "write_tag(tag, bytes,", "write_tag(tag, bytes * 0,"),
    "reads_before_tag": ("印を調べる前に読み始める。その間に変わった file の印を、古い中身に付けてしまう。",
                         "    let Ok(status) = Logged::metadata(&mut file) else {",
                         "    let _ = file.read(&mut *tag);\n    let Ok(status) = Logged::metadata(&mut file) else {"),
    "tags_too_large": ("大きすぎて送れない file にも印を付ける。条件がなければ 500 なのに、`*` を送られると 304 を返す。",
                       "if bytes >= LARGEST as u64 {", "if bytes > LARGEST as u64 {"),
    "unread_as_read": ("304 と決めて読まなかった file を、空の file として 200 で返す。", "return Found::Unread;", "return Found::Read(Box::new([0; LARGEST]), 0);"),
    "ignores_if_match": ("求められた印と違っても、412 を返さずに続ける。", "if lacks_tag(request, tag) {", "if lacks_tag(request, tag) && name.len() == 0 {"),
    "none_match_first": ("`If-Match` より先に `If-None-Match` を見て、412 のはずが 304 になる。",
                         "if lacks_tag(request, tag) {", "if lacks_tag(request, tag) && !names_tag(request, tag) {"),
    "range_on_head": ("HEAD でも範囲を見て、本文の付いた 206 を返す。", "if with_body && count > 0 {", "if count < LARGEST && count > 0 {"),
    "outside_as_whole": ("file の外を頼まれたときに、416 ではなく全体を 200 で返す。", "None => build_outside(page, tag, count, stays),",
                         "None => build_tagged(page, tag, name, contents, with_body, stays),"),
    "forgets_other_tag": ("いまの印ではなく、空の印で `If-Range` を確かめる。変わっていない file でも、範囲に応じなくなる。",
                          "asks_range(request, tag)", 'asks_range(request, b"")'),
    "stays_after_304": ("304 のときだけ、閉じるのに「続ける」と伝える。", "build_unmodified(page, tag, stays)", "build_unmodified(page, tag, true)"),
}


def home(source):
    """写す元のフォルダー。実行ファイルは servers/、ライブラリは parts/ にある。"""
    return next(ROOT / group / source for group in ("servers", "parts") if (ROOT / group / source).is_dir())


def make(source, short, why, changes, proof_changes=(), dropped=()):
    name = f"{source}_{short}"
    main = "main.rt" if (home(source) / "src/main.rt").exists() else "lib.rt"
    folder = TARGET / name
    if folder.exists():
        shutil.rmtree(folder)
    shutil.copytree(home(source), folder)
    for file in folder.rglob("*"):
        if not file.is_file():
            continue
        text = file.read_text()
        text = text.replace(f"Rattle.{source}.", f"Rattle.{name}.").replace(f'name = "{source}"', f'name = "{name}"')
        if file.name == main:
            for old, new in changes:
                assert text.count(old) == 1, f"{name}: 壊す場所が 1 つに決まらない（{text.count(old)} か所）: {old}"
                text = text.replace(old, new)
            text = f"//! わざと壊した版: {why}\n//! 拒否されるのが正しい。\n//!\n" + text
        if "proofs" in file.parts:
            for old, new in proof_changes:
                text = text.replace(old, new)
            for goal in dropped:
                text = re.sub(rf"^pub {goal} .*?(?=\n\n|\Z)", "", text, flags=re.M | re.S)
        file.write_text(text)


TABLES = {"request": REQUEST, "files": FILES, "answers": ANSWERS, "clock": CLOCK, "listener": LISTENER,
          "connection": CONNECTION, "journal": JOURNAL, "epoll": EPOLL, "web_file": WEB_FILE}
def files_of(folder):
    return {file.relative_to(folder) for file in folder.rglob("*") if file.is_file()}


for kind, table in TABLES.items():
    for short, (why, old, new, *dropped) in table.items():
        make(kind, short, why, [(old, new)], dropped=dropped[0] if dropped else ())
for short, (why, changes, proof_changes) in LISTENER_MANY.items():
    make("listener", short, why, changes, proof_changes)
# 判定を逆にすると、証明で使う名前も変わる。名前の違いだけで拒否されないよう、証明の側も合わせる
make("web_file", "sends_when_late", "時間内か時間切れかを取り違える。時間切れになってから送る。",
     [("let Some(false) = is_late(connection, started, TIME_LIMIT) else", "let Some(true) = is_late(connection, started, TIME_LIMIT) else")],
     [("if-is_late-eq0", "if-is_late-eq")])
make("web_file", "stays_after_close", "「閉じる」と伝えたときに続け、「続ける」と伝えたときに閉じる。",
     [("        if !stays {\n", "        if stays {\n")], [("if-not-stays", "if-stays")])
make("web_file", "tags_directory", "普通の file かどうかを逆に見る。directory に印を付け、`*` を送られると 304 を返す。",
     [("if !status.is_file() {", "if status.is_file() {")], [("not-is_file", "is_file")])
if ONLY_CHECK:
    old = [made.name for made in sorted(TARGET.iterdir())
           if files_of(made) != files_of(ROOT / "broken" / made.name)
           or any(not filecmp.cmp(made / file, ROOT / "broken" / made.name / file, shallow=False) for file in files_of(made))]
    shutil.rmtree(TARGET)
    if old:
        sys.exit(f"broken/ が古い（{len(old)} 件。{old[0]} など）。httpd/make_broken.py で作り直す")
    sys.exit()
print("作り直した: " + "、".join(f"{kind} {len(table)} 件" for kind, table in TABLES.items()) + f"、listener（何か所も変えるもの）{len(LISTENER_MANY)} 件、web_file（証明も合わせるもの）3 件")
