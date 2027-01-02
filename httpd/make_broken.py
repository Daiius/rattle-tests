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
    "no_authority": ("`http://` のあとの host がなくても通す。", 'same_name(parts.0, b"http://") && names_host(parts.1)', 'same_name(parts.0, b"http://")'),
    "empty_path": ("`http://a` の path を、`/` ではなく空とする。", 'if path.len() == 0 { b"/" } else { path }', "path"),
    "empty_method": ("空のメソッドを通す。", "    bytes.len() > 0\n}\n\n/// host が", "    true\n}\n\n/// host が"),
    "refuses_dash": ("正しい `-` 入りのメソッドを断る。厳しすぎるのも、文法との食い違いである。", " || byte == 45) {", ") {"),
    "out_of_bounds": ("空かどうかを確かめずに先頭を見る。空のrequest targetでパニックする。",
                      "bytes.len() > 0 && (bytes[0] == 47", "(bytes[0] == 47"),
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
    "zero_in_value": ("値に NUL を許す。", "    byte == 9 || (32 <=", "    byte == 9 || byte == 0 || (32 <="),
    "line_feed_only": ("行末の CR がなくても通す。", " && value.len() + 1 == rest.len()", ""),
    "unfinished": ("空行の前で途切れていても通す。", "if row.len() == rest.len() {\n            return None;",
                   "if row.len() == rest.len() {\n            return finish(host, framing, used, rest);"),
    "skips_bad_row": ("形の崩れた行を、断らずに読み飛ばす。",
                      "let Some(header) = parse_header(row) else {\n            return None;",
                      "let Some(header) = parse_header(row) else {\n            used += row.len() + 1;\n"
                      "            rest = after(10, rest);\n            continue;"),
    # ---- 本文の長さ
    "two_lengths": ("2 つめの `Content-Length` を無視する。本文の終わりが、ソフトによって変わってしまう。",
                    "Some(_) => None,\n            None => match", "Some(_) => Some((host, framing)),\n            None => match"),
    "length_then_chunked": ("`Content-Length` のあとの `Transfer-Encoding` を無視する。ほかのソフトと、終わりの位置が食い違う。",
                            "Some(_) => None,\n            None => if", "Some(_) => Some((host, framing)),\n            None => if"),
    "chunked": ("`Transfer-Encoding` を見逃す。`Content-Length` と併用されると、終わりの位置を取り違える。",
                '*b"Transfer-Encoding"', '*b"Transfer_Encoding"'),
    "any_coding": ("知らない `Transfer-Encoding` を、断らずに無視する。本文が、次のリクエストとして読まれる。",
                   "Some((host, Some(Framing::InChunks))) } else { None }", "Some((host, Some(Framing::InChunks))) } else { Some((host, framing)) }"),
    # ---- chunked の本文
    "decimal_chunk": ("chunk の長さを 10 進数として読む。`10` が 16 でなく 10 になり、残りが次のリクエストになる。", "size * 16 + it", "size * 10 + it"),
    "unbounded_chunk": ("chunk の長さの上限を確かめない。長い数で桁があふれる。",
                        "if size <= LARGEST { Some(Place::Sizing(size)) } else { None }", "if size <= LARGEST { Some(Place::Sizing(size)) } else { Some(Place::Sizing(size)) }"),
    "long_chunk": ("chunk の中身を、1 byte 多く読む。", "Place::Reading(size - 1)", "Place::Reading(size)"),
    "line_feed_in_note": ("chunk の拡張の中に、CR のない LF を許す。行の終わりをほかのソフトと違う場所で見つける。",
                          "is_value_byte(byte) {\n            Some(Place::Noting(size))", "is_value_byte(byte) || byte == 10 {\n            Some(Place::Noting(size))"),
    "no_return_after_chunk": ("chunk の中身のあとが CR でなくても通す。", "only(13, byte, Place::Closing)", "Some(Place::Closing)"),
    "stops_at_zero": ("長さ 0 の chunk だけで終わったことにする。trailer と空行が、次のリクエストの始まりに見える。",
                      "if size == 0 { Place::Row }", "if size == 0 { Place::Finished }"),
    "too_early": ("途中の chunked の本文が終わるまでの長さを、少なく見積もる。", "Place::Start => 5,", "Place::Start => 0,"),
    "overflow": ("数の上限を確かめない。長い数で桁があふれる。",
                 "        if number > LARGEST {\n            return None;\n        }\n", ""),
    "forgets_body": ("全体の長さに、本文を足し忘れる。", "Some(Framing::Counted(size)) => Some(used + size),", "Some(Framing::Counted(_)) => Some(used),"),
    # ---- `Connection`
    "ignores_close": ("`Connection` に何が書いてあっても、続けてよいとみなす。",
                      "!same_name(header.name, &CONNECTION) || same_name(word(header.value), &KEEP_ALIVE)", "true"),
    "first_row_only": ("`Connection` を、最初のヘッダーでしか探さない。",
                       "                if !allows_next(header) {\n                    return false;\n                }\n",
                       "                if !allows_next(header) {\n                    return false;\n                }\n"
                       "                if line.target.len() < more.len() {\n                    return true;\n                }\n"),
    # ---- `Expect`
    "any_expectation": ("`Expect` に何が書いてあっても、`100-continue` とみなす。", "&& same_name(word(header.value), &CONTINUE)", "&& word(header.value).len() > 0"),
    "last_expectation": ("`Expect` のあとに別のヘッダーがあると、忘れる。", "found = is_expecting(header) || found;", "found = is_expecting(header);"),
    # ---- `If-None-Match`
    "tag_by_prefix": ("印の先頭が合っていれば、同じ印とみなす。", "    bare == tag\n", "    tag.starts_with(bare)\n"),
    "first_tag_only": ("`,` で並んだ印の、最初の 1 つしか見ない。", "if item.len() == rest.len() {", "if item.len() <= rest.len() {"),
    "star_among_tags": ("ほかの印と並んだ `*` も、「何でもよい」と読む。`\"a,*,b\"` という 1 つの印を取り違える。",
                        "    bare == tag\n", '    bare == tag || it == b"*"\n'),
    "refuses_weak": ("`W/` の付いた印を、別の印とみなす。", 'if weak && it.starts_with(b"W/") {', 'if weak && it.starts_with(b"w/") {'),
    "if_match_takes_weak": ("`If-Match` でも `W/` を外して比べる。中身が同じとは限らない印で、範囲の続きを渡してしまう。",
                            'if weak && it.starts_with(b"W/") {', 'if it.starts_with(b"W/") {'),
    "if_match_as_none": ("`If-Match` がなくても、求める印が違うとみなす。", "Some(found) => !found,\n        None => false,", "Some(found) => !found,\n        None => true,"),
    "date_beats_tag": ("印で尋ねるヘッダーがあっても、日付の条件を読む。", "let Some(None) = lone(line.rest, over) else {", "let Some(None) = lone(line.rest, b\"\") else {"),
    "keeps_front_blanks": ("日付の前の空白を除かない。", "Some(trim_end(skip_blanks(value)))", "Some(trim_end(value.split_at(0).1))"),
    "cuts_last_letter": ("後ろの空白を除くつもりで、最後の 1 文字も落とす。", "return value.split_at(size).0;", "return value.split_at(size - 1).0;"),
    "last_row_only": ("`If-None-Match` がいくつかの行に分かれていると、最後の 1 行しか見ない。",
                      "found = noted(name, weak, tag, found, header);", "found = noted(name, weak, tag, None, header);"),
    # ---- `Range`
    "reversed_range": ("`bytes=5-4` のような、終わりが始まりより前にある範囲を通す。", "if from <= to {", "if from <= to + 1 {"),
    "any_unit": ("`bytes` ではない単位の範囲を、byte の範囲として読む。", 'same_name(before(61, it), b"bytes")', "before(61, it).len() > 0"),
    "ignores_if_range": ("`If-Range` の印を比べない。file が変わったあとも続きだけを送り、client の手元で古い前半と新しい後半がつながる。",
                         "Some(Some(value)) => word(value) == tag,", "Some(Some(value)) => word(value).len() > 0,"),
    "first_of_two": ("`Range` が 2 つあるときに、断らずに後のほうを信じる。", "if found.is_some() {", "if found.is_some() && name.len() == 0 {"),
    # ---- 名乗り
    "any_scheme": ("`Basic` など、`Bearer` でない名乗り方の値も token とみなす。", "if !same_name(parts.0, &BEARER) {", "if parts.0.is_empty() {",
                   ["credential-returns-then-not-same_name", "credential-returns"]),
    "empty_token": ("token のない `Authorization: Bearer` を、空の token とみなす。", "if sent.is_empty() { None } else { Some(sent) }", "Some(sent)", ["credential-returns"]),
    # ---- 本文の切り出し
    "body_with_next": ("本文の後ろに届いた次のリクエストまで、本文に入れる。", "Some(input.split_at(size).0.split_at(size - count).1)", "Some(input.split_at(size - count).1)"),
    "body_of_chunks": ("chunked の本文を、長さ 0 の本文とみなす。", "    let Some(None) = lone(headers, &TRANSFER_ENCODING) else {\n        return None;\n    };\n", ""),
    "token_and_more": ("token のあとに別の語が続いていても、まとめて token とみなす。", "let sent = word(parts.1);", "let sent = skip_blanks(parts.1);", ["credential-returns"]),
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
                   "if same(method, &pages::GET) {\n        match checked", "if method.len() > 0 {\n        match checked"),
    "keeps_query": ("request targetから `?` 以降を切り離さない。`/health?x=1` が 404 になる。",
                    "decoded(target_path(request.target), &mut place)", "decoded(request.target, &mut place)"),
    "head_with_body": ("HEAD にも本文を付ける。keep-alive なら、次の応答の先頭と取り違えられる。",
                       "head_of(full_reply(stays, input, size, &pages::GET, path))", "full_reply(stays, input, size, &pages::GET, path)"),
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
                 "if size > LIMIT { &pages::CONTENT_TOO_LARGE } else { route(stays, input, method, path) }", "route(stays, input, method, path)"),
    # ---- 読み終える前に決まる応答、条件
    "waits_expecting": ("`Expect: 100-continue` の client が返事を待っているのに、本文を待ち続ける。", " || expects(input)", ""),
    "refuses_with_body": ("HEAD を断るときに、本文を付ける。", "if input.starts_with(&pages::HEAD_LINE) { head_of(page) } else { page }", "page"),
    "blames_headers": ("1 行目が長すぎるときにも、414 ではなく 431 を返す。", "if has_line(input) {", "if has_line(input) || input.len() > 0 {"),
    "ignores_if_match": ("`If-Match` に合わないのに、頼まれたことをする。", "if lacks_tag(input, &pages::NO_TAG) {", 'if lacks_tag(b"", &pages::NO_TAG) {'),
    "takes_empty_tag": ("印のない応答なのに、`If-None-Match` の空の印に合うとみなす。", "else if names_tag(input, &pages::NO_TAG)", 'else if names_tag(input, b"")'),
    "ignores_conditions": ("file を返すときに、条件を見ない。", "if let Some(other) = checked(stays, input, with_body) {", 'if let Some(other) = checked(stays, b"", with_body) {'),
    # ---- `%` の復号
    "raw_path": ("ページを選ぶときだけ、復号する前の path を見る。`/%68ealth` が、file とページとで違うものを指す。",
                 "decoded(target_path(request.target), &mut place)", "target_path(request.target)"),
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
    "late_with_body": ("届いた分を見ずに 408 を返す。HEAD にも本文を付けてしまう。", "late_answer(self.input.split_at(self.count).0)", "late_answer(self.input.split_at(0).0)"),
    "ignores_conditions": ("file を返すときに、条件を見ない。", "match checked(stays, input, with_body) {", 'match checked(stays, b"", with_body) {'),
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

# 約束の側は `servers/epoll/proofs/Meaning.antt` の補題が試す。ここには、約束が実際のコードに付いているかを見る代表を、関数ごとに置く
EPOLL = {
    "leaks_fd": ("会話が終わっても閉じずに、slot だけを空ける。",
                 "        unsafe { linux::close(slot.connection.descriptor()) };\n", "", ["turn-close-always", "turn-returns"]),
    "ignores_registration": ("epoll に登録できなかった接続とも、会話を始める。",
                             "            return Arrival::One;\n        }\n    }\n",
                             "            return Arrival::One;\n        }\n    } else {\n        slot.connection.start(client, 0);\n    }\n"),
    "wrong_event_offset": ("知らせの目印を、違う場所から読む。", "events[index * EVENT + 4]", "events[index * EVENT]"),
    "sleeps_with_free_slot": ("眠ってよいかの判断が、あべこべ。空いた slot と並んでいる接続があるのに、1 秒眠る。",
                              "let time = if again { 0 } else { 1000 };", "let time = if again { 1000 } else { 0 };"),
    "never_yields": ("待たせている接続があっても、遊んでいる接続に譲らせない。32 本の keep-alive で、ほかの client を締め出せる。",
                     "let crowded = pending;", "let crowded = false;"),
    "misreads_check": ("並んでいるかどうかを、あべこべに読む。待っている client を忘れて眠る。", "linux::poll(&mut entry, 1, 0) != 0", "linux::poll(&mut entry, 1, 0) == 0"),
    "forgets_sigterm": ("SIGINT だけを受け取る。SIGTERM は block したまま、誰も読まない。", "&[2, 64, 0, 0, 0, 0, 0, 0]", "&[2, 0, 0, 0, 0, 0, 0, 0]"),
    "stops_uncalled": ("新しい接続の知らせを、終わるように頼まれたと取り違える。", "News { ready, arrived, called }", "News { ready, arrived, called: arrived }"),
    "misses_first_slot": ("最初の slot を見ずに、全部空いたとみなす。", "    for number in 0..SLOTS {\n        if slots[number].is_open {\n            return", "    for number in 1..SLOTS {\n        if slots[number].is_open {\n            return"),
}

# std の File で接続と file を扱う版。約束は session をまたいで書いてある
# 条件で書いた約束は `servers/web_file/proofs/Meaning.antt` の補題が試す。ここには、約束が実際のコードに付いているかを見る代表だけを置く
WEB_FILE = {
    "follows_symlinks": ("O_NOFOLLOW を付けずに開く。`public/` の中の symlink から外の file を返してしまう。",
                         "const OPEN_FLAGS: u32 = 0xa0900;", "const OPEN_FLAGS: u32 = 0x80900;"),
    "opens_unasked": ("頼まれていない file を開いて返す。", "let found = fetch(today, session, request, name, &mut tag, &mut written);",
                      "let found = fetch(today, session, request, b\"hello.html\", &mut tag, &mut written);"),
    "sends_from_start": ("続きではなく、応答を最初から送り直す。", "let (_, rest) = response.split_at(start);",
                         "let (_, rest) = response.split_at(0);"),
    "outside_as_whole": ("file の外を頼まれたときに、416 ではなく全体を 200 で返す。", "None => build_outside(page, tag, count, stays),",
                         "None => build_tagged(page, tag, name, contents, with_body, stays),"),
    "stays_after_cut": ("応答を送り終える前に時間切れになっても、次のリクエストを待つ。",
                        "            return false;\n        };\n        let (_, rest)", "            return true;\n        };\n        let (_, rest)"),
    # ---- 日付と、304・412 の条件の間違いは、`try_web_file.sh` と `try_notes.sh` で確かめる
    # ---- アクセスログ。同じ行を 2 度書く間違いは、`try_log.sh` で確かめる
    "logs_nothing": ("いつも成り立たない条件を付けて、ログを書かない。", "    let _ = log.write(place.split_at(size).0);",
                     "    if size == 0 {\n        let _ = log.write(place.split_at(size).0);\n    }"),
    "logs_cut": ("途中で切れた応答も、送り終えたとしてログに残す。", "response).await {\n            return;", "response).await {\n            journal(&mut log, request, response);\n            return;"),
    "logs_other": ("届いたリクエストではなく、応答の 1 行目をログに書く。", "journal(&mut log, request, response);", "journal(&mut log, response, response);"),
    "logs_too_little": ("ログには最初の 1 文字しか残さない。", "log.write(place.split_at(size).0)", "log.write(place.split_at(1).0)"),
    # ---- 時間切れと、応答の数。10 秒で打ち切ることと、100 個で閉じることは、`try_web_file.sh` と `try_keepalive.sh` で確かめる
    "late_as_whole": ("時間切れを、リクエストがそろったと偽る。途中までの token や名前に応答してしまう。",
                      "return Some((size, true)),", "return Some((size, false)),"),
    # ---- panic。終わった会話をまた `poll` する間違いは、`runtime/parts/tasks` の版で確かめる。待ち受けと signal の間違いは `runtime/parts/listening` の版で
    "panics_on_long": ("長いリクエストが来ると panic する。", "        let stays = may_stay(request,", "        assert!(size < 4000);\n        let stays = may_stay(request,"),
    # ---- token の表。読み方の間違いは、`keys` の版で確かめる
    "keys_later": ("待ち受けを始めてから token の表を読む。最初の呼び出しではないので、別の file の履歴と区別できない。",
                   "    let Some(keys) = load_keys() else {\n        return 1;\n    };\n    let Some(mut listening) = Listening::start(&ADDRESS) else {\n        return 1;\n    };\n", "    let Some(mut listening) = Listening::start(&ADDRESS) else {\n        return 1;\n    };\n    let Some(keys) = load_keys() else {\n        return 1;\n    };\n"),
    "keys_public": ("token の表を `public/` の中から読む。client が GET で読めてしまう。", 'open_with(b"keys\\0"', 'open_with(b"public/keys\\0"'),
    "keys_half": ("途中で読めなくなっても、そこまでの行を表とする。", "            Err(_) => break,\n        }\n    }\n    // 読めなくなったか",
                  "            Err(_) => {\n                let _ = file.close();\n                return read_keys(contents.split_at(count).0);\n            }\n        }\n    }\n    // 読めなくなったか"),
    # ---- note。部品の中の間違いは、`notes`・`replies`・`asks`・`request` の版で確かめる
    "notes_as_first": ("誰にでも、利用者 1 として答える。", "let caller = caller_of(book, request);", "let caller = Some(1);", ["answer_note-invariant_of", "answer_note-returns"]),
    "notes_planted": ("頼まれていない note を、利用者 1 のものとして足す。", "    let reply = reply_to(caller,", "    notes.push(Note { owner: 1, words: Vec::new() });\n    let reply = reply_to(caller,",
                      ["answer_note-invariant_of", "answer_note-returns"]),
    "notes_reads_leftover": ("届いた分だけでなく、置き場の全部を読む。同じ接続の前のリクエストの token で答えうる。", "answer_ours(book, request, stays, session)", "answer_ours(book, &input, stays, session)",
                             ["converse-answer_ours-ours-requires-clause-heard", "converse-fetch-found-requires-clause-asked", "converse-send-requires-clause-answers", "converse-begin-requires"]),
    "notes_from_file": ("note への頼みに、`public/notes` という file で答える。token は見ない。", "        return Ours::Page(answer_note(book, request, stays, ask), None);", "        return Ours::Elsewhere(session);", ["answer_ours-returns-in-Some"]),
    "notes_say_stay": ("note の応答では、閉じるときにも「閉じる」と伝えない。", "write(&mut page, stays, shows_body(request), &reply);", "write(&mut page, true, shows_body(request), &reply);", ["answer_note-returns"]),
    # ---- login と session。部品の中の間違いは、`logins`・`sessions` の版で確かめる。
    # logout が表に触れないことと、2 つの login に同じ値を渡すことは、証明では見つからない。`try_session.sh` で確かめる
    "draws_zero": ("乱数の代わりに `/dev/zero` を読む。誰でも値を当てられる。", 'b"/dev/random\\0"', 'b"/dev/zero\\0"'),
    "draws_less": ("乱数を 16 byte しか読まない。残りは 0 のまま使う。", "let count = file.read(&mut bytes);", "let count = file.read(bytes.split_at_mut(16).0);"),
    "value_fixed": ("読んだ乱数を使わず、いつも同じ値を渡す。", "let value = hex(&bytes);", "let value = hex(&[7; 32]);", ["log_in-returns"]),
    "login_as_first": ("誰の login でも、利用者 1 の session を始める。", "Ours::Page(page, Some((user, value)))", "Ours::Page(page, Some((1, value)))", ["log_in-returns"]),
    "begins_early": ("応答を送る前に session を始める。途中で切れて client に届かなかった値も、使えるようになる。",
                     "    Ours::Page(page, Some((user, value)))", "    begin(book, user, hex(&bytes));\n    Ours::Page(page, Some((user, value)))"),
    "begins_other": ("client に渡したものとは違う値で session を始める。", "            begin(book, user, value);", "            begin(book, user, Vec::new());", ["converse-begin-requires"]),
    "cookie_as_first": ("session が見つかれば、利用者 1 とみなす。", "    let owner = table.owner(value);", "    let owner = if table.owner(value).is_some() { Some(1) } else { None };"),
    "cookie_for_all": ("知らない値でも、利用者 1 とみなす。", "        return session_owner(book, value);", "        let _ = session_owner(book, value);\n        return Some(1);"),
    "logs_value": ("始めた session の値を、ログに書く。", "            begin(book, user, value);", "            let _ = log.write(&value);\n            begin(book, user, value);"),
    "login_says_ok": ("知らない token での login に、401 ではなく logout の応答を返す。", "let Some(user) = token_holder(book, request) else {\n        return Ours::Page(session_page(request, stays, Page::Refused), None);",
                      "let Some(user) = token_holder(book, request) else {\n        return Ours::Page(session_page(request, stays, Page::Ended), None);", ["log_in-returns-else-token_holder"]),
}


def home(source):
    """写す元のフォルダー。実行ファイルは servers/、ライブラリは parts/ にある。"""
    return next(ROOT / group / source for group in ("servers", "parts") if (ROOT / group / source).is_dir())


made_names = set()


def make(source, short, why, changes, proof_changes=(), dropped=()):
    name = f"{source}_{short}"
    made_names.add(name)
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
                text = re.sub(rf"^ *pub {goal} .*?(?=\n\n|\Z)", "", text, flags=re.M | re.S)
        file.write_text(text)


DATES = {
    # ---- 書く
    "julian": ("100 で割り切れる年を、いつもうるう年とする。2100 年 3 月から 1 日ずれる。",
               "year % 4 == 0 && (year % 100 != 0 || year % 400 == 0)", "year % 4 == 0"),
    "day_from_zero": ("日を 0 から数えて書く。", "two(day + 1)", "two(day)"),
    "wrong_weekday": ("曜日が 1 日ずれる。", "(days + 4) % 7", "(days + 3) % 7"),
    # ---- 読む
    "any_weekday": ("書き直して比べることをしない。ない日付や、曜日の違う日付も読んでしまう。",
                    "seconds >= 253402300800 || !same(&date(seconds), value)", "seconds >= 253402300800"),
    "always_past": ("2 桁の年を、いつも今の世紀とみなす。`94` が 2094 年になる。",
                    "(this_year + 50).saturating_sub(year) / 100 * 100 + year", "this_year / 100 * 100 + year"),
    "only_new": ("RFC 850 の書き方を断る。厳しすぎるのも誤りである。", "if !is_850(front, rest) {", "if true {"),
    "short_input": ("長さを確かめずに 4 文字目を見る。短い値でパニックする。",
                    "if value.len() == 29 && value[3] == b',' {", "if value[3] == b',' && value.len() == 29 {"),
    # ---- 応答に入れる
    "date_first": ("`Date` の行を、1 行目より前に入れる。", "first_size(place.split_at(LINE).1.split_at(size).0)",
                   "first_size(place.split_at(LINE).1.split_at(0).0)"),
    "leaves_gap": ("`Last-Modified` を付けないとき、応答を先頭へ動かすのを忘れる。", "place.copy_within(NOTE..NOTE + size, 0);", "place.copy_within(NOTE..NOTE, 0);"),
    "copies_short": ("1 行目を 1 byte 短く写す。", "place.copy_within(LINE..LINE + count, 0);", "place.copy_within(LINE..LINE + count.saturating_sub(1), 0);"),
}


ASKS = {
    "any_write": ("`POST` でなくても、`GET` と `HEAD` のほかは追加とみなす。", '} else if request.method == b"POST" {', "} else if request.method.len() > 0 {"),
    "head_adds": ("`HEAD` を読むだけの頼みとみなさない。", 'method == b"GET" || method == b"HEAD"', 'method == b"GET"'),
    "half_body": ("本文が全部届く前に、あるだけを note にする。", "if request.size > input.len() {\n        return None;\n    }", "let size = if request.size > input.len() { input.len() } else { request.size };",),
    "zero_for_bad": ("番号でないものを、0 番とみなす。", "None => Some(Spot::Nowhere),", "None => Some(Spot::At(0)),"),
    "raw_path": ("`%` を復号する前の綴りで決める。同じ場所なのに、note の場所ではないとみなす。",
                 "spot_of(decoded(target_path(request.target), &mut place))", "spot_of(target_path(request.target))"),
    "near_path": ("`/notes` で始まれば、どこでも note の場所とみなす。", 'path.starts_with(b"/notes/")', 'path.starts_with(b"/notes")'),
    "empty_for_chunks": ("区切って送られてきた本文を、空の note として預かる。", "return Ask::Unmeasured;", "return Ask::Add(Vec::new());"),
}

KEYS = {
    "short_token": ("短い token も受け入れる。", "token.len() < SHORTEST || !is_visible(token)", "!is_visible(token)"),
    "seen_twice": ("同じ token が 2 回出ても断らない。1 つの token が 2 人を指す。",
                   "if holder(&keys, &key.token).is_some() {\n            return None;\n        }", "", ["read_keys-loop-rest-preserved"]),
    "skips_rest": ("形が違う行があれば、そこまでの行だけで始める。", "= read_line(rest) else {\n            return None;", "= read_line(rest) else {\n            return Some(keys);"),
    "one_user": ("番号を読まず、誰の token も利用者 1 のものにする。", "Key { token: copy, user }", "Key { token: copy, user: 1 }"),
    "any_byte": ("空白や制御文字の混ざった token も受け入れる。", "token.len() < SHORTEST || !is_visible(token)", "token.len() < SHORTEST"),
}

REPLIES = {
    "stored": ("`Cache-Control: no-store` を付けない。途中の cache が、note を別の人に渡しうる。", 'b"Cache-Control: no-store\\r\\nX-', 'b"X-'),
    "wrong_length": ("`Content-Length` に、本文ではないものの長さを書く。", "add_number(place, body.len());", "add_number(place, start.len());"),
    "no_sizes": ("一覧に長さを書かない。改行の入った note と、2 つの note を区別できない。", "        add_number(&mut body, words.len());\n", ""),
    "head_with_body": ("HEAD にも本文を返す。", "if with_body {\n        add(place, body);\n    }", "add(place, body);"),
    "hides_close": ("続けるときに「閉じる」と伝え、閉じるときには伝えない。", "if !stays {", "if stays {"),
    "no_challenge": ("401 に `WWW-Authenticate` を付けない。", "WWW-Authenticate: Bearer\\r\\n", ""),
    "runs_notes": ("note を HTML として返す。client が書いた script を、browser が実行しうる。", "application/octet-stream", "text/html"),
    "wrong_place": ("追加した場所として、いつも 0 番を伝える。", "created(place, stays, with_body, *number)", "created(place, stays, with_body, 0)"),
}
NOTES = {
    # ---- 漏れる
    "lists_all": ("一覧に、ほかの人の note も入れる。", "if note.owner == user {\n            mine.push", "if user == user {\n            mine.push"),
    "finds_any": ("番号を全員の表での番号とみなし、ほかの人の note も返す。",
                  "if note.owner == user {\n            if left == 0", "if user == user {\n            if left == 0"),
    "counts_all": ("全員の note を数える。応答の番号と断り方から、ほかの人の件数が分かる。",
                   "if note.owner == user {\n            n += 1", "if user == user {\n            n += 1"),
    "shares_limit": ("上限だけを、全員の合計で決める。断られたことから、ほかの人の使用量が分かる。", "if place >= 100 {", "if notes.len() >= 100 {"),
    "prefix_token": ("token の先頭が合えば通す。", "key.token.as_slice() == sent", "key.token.as_slice().starts_with(sent)"),
    "greets_strangers": ("知らない token を、利用者 0 として扱う。", "        return Reply::Stranger;", "        return Reply::Listed(view(0, notes));"),
    "wrong_owner": ("いつも利用者 1 の note として足す。", "Note { owner: user, words }", "Note { owner: 1, words }"),
    # ---- 役に立たない
    "forgets": ("足したと答えて、足さない。", "    notes.push(Note { owner: user, words });\n", ""),
    "no_limit": ("件数の上限を 1 つ多くする。", "if place >= 100 {", "if place >= 101 {"),
    "too_long": ("長さの上限を 1 byte 多くする。", "words.len() > 2048", "words.len() > 2049"),
    "wrong_place": ("応答の番号が 1 つずれる。", "Reply::Added(place)\n}", "Reply::Added(place + 1)\n}"),
}


LOGINS = {
    # ---- 誰が名乗っているか
    "any_site": ("どの site のページが送らせた追加も受け入れる。", "Some(Some(value)) => word(value) == b\"same-origin\",", "Some(Some(value)) => word(value).len() > 0,"),
    "same_site": ("同じ domain の別の host のページも、自分の site とみなす。", 'word(value) == b"same-origin"', 'word(value) == b"same-origin" || word(value) == b"same-site"'),
    "no_site_ok": ("`Sec-Fetch-Site` がなければ、自分の site からとみなす。", "        _ => false,\n    }\n}\n\n/// 何も変えない", "        _ => true,\n    }\n}\n\n/// 何も変えない"),
    "always_reads": ("どの頼みも、何も変えないとみなす。", "Some(request) => reads(request.method),", "Some(request) => request.method.len() > 0,"),
    "both_by_token": ("session の cookie も付いているのに、token だけを見る。", "        Some(None) => bearer(input),\n        _ => None,", "        Some(_) => bearer(input),\n        None => None,"),
    "both_by_cookie": ("`Authorization` も付いているのに、cookie だけを見る。", 'let Some(None) = field(input, b"Authorization") else {', 'let Some(_) = field(input, b"Authorization") else {'),
    "last_cookie": ("session の cookie が 2 つあれば、後ろのものを使う。", "            if found.is_some() {\n                return None;\n            }\n", "", ["session_in-returns-then-is_some"]),
    "other_cookie": ("名前の違う cookie を、session の値とみなす。", 'inner.starts_with(b"__Host-session=")', 'inner.starts_with(b"__Host-sessio")'),
    # ---- 頼みと応答
    "get_logs_out": ("`GET` でも logout する。画像の URL を踏むだけで終わる。", 'request.method == b"DELETE"', 'request.method.len() > 0'),
    "wrong_hex": ("上の 4 bit を 2 度書く。値の半分が、推測の役に立つ。", "digit(byte % 16)", "digit(byte / 16)"),
    "for_scripts": ("`HttpOnly` を付けない。ページの script が値を読める。", "Path=/; Secure; HttpOnly; SameSite=Strict\\r\\n\");", "Path=/; Secure; SameSite=Strict\\r\\n\");"),
    "for_plain_http": ("`Secure` を付けない。暗号化していない接続でも送られる。", "Path=/; Secure; HttpOnly; SameSite=Strict\\r\\n\");", "Path=/; HttpOnly; SameSite=Strict\\r\\n\");"),
    "keeps_cookie": ("logout しても、cookie を捨てさせない。", "; Max-Age=0", ""),
}

SESSIONS = {
    "ends_first": ("同じ値の session が 2 つあるとき、最初の 1 つだけを終える。", "if self.all[at].value.as_slice() == sent {\n                let _ = self.all.remove(at);", "if self.all[at].value.as_slice() == sent {\n                let _ = self.all.remove(at);\n                return;"),
    "ends_none": ("頼まれた値ではなく、空の値と比べる。頼まれた session が残る。", "if self.all[at].value.as_slice() == sent {", "if self.all[at].value.as_slice() == b\"\" {"),
    "wrong_user": ("誰の login でも、利用者 1 の session を始める。", "self.all.push(Session { value, user });", "self.all.push(Session { value, user: 1 });"),
    "any_value": ("値を見ずに、最初の session の持ち主とみなす。", "if session.value.as_slice() == sent {", "if sent == sent {"),
    "prefix_value": ("値の先頭が合えば通す。", "session.value.as_slice() == sent", "session.value.as_slice().starts_with(sent)"),
    "greets_strangers": ("見つからなければ、利用者 1 とみなす。", "        None\n    }\n\n    /// login した人", "        Some(1)\n    }\n\n    /// login した人"),
}


TABLES = {"dates": DATES, "request": REQUEST, "files": FILES, "answers": ANSWERS, "clock": CLOCK,
          "connection": CONNECTION, "journal": JOURNAL, "epoll": EPOLL, "notes": NOTES, "replies": REPLIES, "asks": ASKS, "keys": KEYS, "logins": LOGINS, "sessions": SESSIONS, "web_file": WEB_FILE}
def files_of(folder):
    return {file.relative_to(folder) for file in folder.rglob("*") if file.is_file()}


for kind, table in TABLES.items():
    for short, (why, old, new, *dropped) in table.items():
        make(kind, short, why, [(old, new)], dropped=dropped[0] if dropped else ())
# 定義が消えた版の folder も片付ける。残っていると check.sh が検査してしまう。消すのは、ここで作ったものだけ
for folder in TARGET.iterdir():
    main = next((folder / "src" / file for file in ("main.rt", "lib.rt") if (folder / "src" / file).exists()), None)
    if folder.name.startswith(tuple(f"{kind}_" for kind in TABLES)) and folder.name not in made_names \
            and main and main.read_text().startswith("//! わざと壊した版"):
        shutil.rmtree(folder)
if ONLY_CHECK:
    old = [made.name for made in sorted(TARGET.iterdir())
           if files_of(made) != files_of(ROOT / "broken" / made.name)
           or any(not filecmp.cmp(made / file, ROOT / "broken" / made.name / file, shallow=False) for file in files_of(made))]
    shutil.rmtree(TARGET)
    if old:
        sys.exit(f"broken/ が古い（{len(old)} 件。{old[0]} など）。httpd/make_broken.py で作り直す")
    sys.exit()
print("作り直した: " + "、".join(f"{kind} {len(table)} 件" for kind, table in TABLES.items()) + f"、web_file（証明も合わせるもの）3 件")
