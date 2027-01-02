# RFC の要件と、それを守っている補題

[RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.txt)（HTTP の意味）と [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.txt)（HTTP/1.1）の要件を、
`httpd/servers/web_file` の約束と突き合わせた（2026-12-27）。目的は、**約束に書き忘れた要件を探すこと**である。
証明も、約束を間違えさせる試験（`tools/weaken_specs.py`）も、書いてある約束しか確かめないので、書き忘れには気付けない。

- 両方の本文から MUST・SHALL・REQUIRED・SHOULD・RECOMMENDED を含む文を抜き出すと 429 ある（MUST を含むもの 285、SHOULD だけのもの 144）。
  そのうち、file を配信するだけの origin server に当てはまるものを人が選んだ。
  client・proxy・cache・TLS の義務と、使っていない機能（PUT、認証、Upgrade、trailer、複数の範囲など）は除いた。**選び方の誤りはありうる。**
- 直す前と直した後の動きは、`web_file` を動かして確かめた。`epoll`（2027-01-03 に消した。git の tag `epoll-server` にある）と `runtime` の `web` は、読み取り（`request`）と応答（`answers`）を共有する。

## 見つけて直した MUST

この表を作るまで、次の 6 つを満たしていなかった。読み取りと応答の約束を直し、3 つの server に反映した。`G`・`A` は下の表と同じ。

| | 要件 | 直す前 | いま | 補題 |
|---|---|---|---|---|
| 1 | absolute-form（`GET http://a/x HTTP/1.1`）を受け付ける（9112 3.2.2 節） | 400 | `/x` と同じ応答。host がないものと `https://` は 400 | `G` `with_authority`・`same_path`・`no_authority`、`A` `with_authority` |
| 2 | chunked を読めること（9112 6.1 節・7.1 節） | 400 で閉じる | 最後の空行まで読む。拡張と trailer は読み飛ばす | `G` `chunks`・`all_parts`・`wrong_size` など、`A` `chunks_wait` |
| 3 | `Expect: 100-continue` には、すぐ 100 か最終の応答を返す（9110 10.1.1 節） | 何も返さず、10 秒で 408 | 本文を待たずに最終の応答を返して閉じる。本文を使うページはないので、100 は送らない | `G` `waits_for_reply`、`A` `answers_expecting` |
| 4 | HEAD の応答に本文を付けない（9110 9.3.2 節） | 400・408・431 には付く | 届いたものが `HEAD ` で始まれば付けない | `A` `no_body_when_refusing` |
| 5 | 長すぎる request target には 414（9112 3 節） | 431 | 上限まで届いても 1 行目が終わっていなければ 414 | `A` `long_target` |
| 6 | `If-Match`・`If-None-Match` を評価する（9110 13.1.1 節・13.1.2 節） | `/` と `/health`、`epoll` と `web` の file では無視 | 印のない応答なので、`If-Match` に印が並べば 412、`If-None-Match: *` なら 304 | `A` `conditions_on_pages`・`conditions_ignored`・`conditions_on_files` |

- 1 と 2 は、`httpd/examples/requests.txt` で「断るかどうかは任されている」（`strict`）と**誤って分類していた**。
  要件の一覧そのものを間違えていたので、証明でも試験でも見つからなかった。
- `Transfer-Encoding` は `chunked` だけのものを 1 つだけ受け付ける。`Content-Length` と両方あれば、これまでどおり断る（9112 6.3 節で許されている）。
- `Expect` は、値の全体が `100-continue` のときだけ見る。`,` でほかの値と並べたものは見ない。
- chunked の途中では、全体の長さがまだ決まらない。`parse` は「いちばん短く終わったときの長さ」を返し、それは必ず今あるものより長い。
  そのため、「後ろに何が続いても読み方は変わらない」（`longer`）は、**全体が届いているとき**の約束になった。

## 解釈によるもの

| 要件 | いまの動き | 考え方 |
|---|---|---|
| 強い validator の条件を満たさない印には `W/` を付ける（9110 8.8.3 節） | `W/` のない印を付ける | nginx と同じ割り切り。印は大きさとナノ秒の更新時刻。Linux 6.13 以降の ext4・tmpfs などでは、fstat で見られたあとの書き換えには必ず新しい時刻が付く（[multigrain timestamps](https://docs.kernel.org/filesystems/multigrain-ts.html)）ので、ふつうに書き換えて同じ印になることはない。時刻を元に戻した場合と、時刻の粗い filesystem では、違う中身に同じ印が付きうる |
| `If-Unmodified-Since` を評価する。更新日時が使えなければ無視する（9110 13.1.4 節） | `web_file` の file では評価する。`/`・`/health` と、`epoll`・`web` では無視する | 無視するほうは `Last-Modified` を送っていないので、「使えない」と読める |

## 満たしている MUST

「補題」は、約束だけから導いたもの。`G` は `httpd/parts/request/proofs/Guarantee.antt`、`A` は `httpd/parts/answers/proofs/Meaning.antt`、
`F` は `httpd/parts/files/proofs/Meaning.antt`、`W` は `httpd/servers/web_file/proofs/Meaning.antt`。
`T` は補題ではなく、`httpd/` の動作試験。`web_file` の仕様を絞ったとき（[web-file-guarantees.md](./web-file-guarantees.md)）に、証明から試験へ移した。
`G` の「読めない」が 400 になることは、`A` の `malformed_is_refused` が、すべての入力について示している。

「種類」は、**全**: すべての入力について示した、**例**: 具体例で示した、**試験**: 動かして確かめた、の区別。

| 要件 | 補題 | 種類 |
|---|---|---|
| **リクエストの読み取り** | | |
| `Host` がない・2 つある・値が正しくないものは 400（9112 3.2 節） | `G` `no_host`・`two_hosts`・`host_with_space`、`A` `no_host`・`two_hosts` | 例 |
| 名前と `:` の間に空白があれば 400（9112 5.1 節） | `G` `space_before_colon`、`A` `broken_header` | 例 |
| 折り返した行は、断るか空白に直す（9112 5.2 節） | `G` `folded` | 例 |
| 1 行目と最初のヘッダーの間の空白（9112 2.2 節）、CR・LF・NUL を含む値（9110 5.5 節）は、断るか直す | `G` `lone_return`・`zero_in_value`、`httpd/examples` の `space_before_first` | 例 |
| 正しくない `Content-Length` は 400 で閉じる（9112 6.3 節） | `G` `not_number`・`with_sign`・`two_numbers`・`two_lengths`、`A` `whole_errors` | 例 |
| 大きな数で桁あふれしない（9110 8.6 節、9112 7.1 節） | `G` `too_long`・`huge_chunk` | 例 |
| chunked が最後でない `Transfer-Encoding` は 400 で閉じる（9112 6.3 節） | `httpd/examples` の `chunked_identity`、`A` `whole_errors` | 例 |
| ヘッダーが全部届くまで、応じない（9110 5.3 節） | `W` `ready_means`・`when_to_hear` | 全 |
| 大きすぎるヘッダーには 4xx（9110 5.4 節） | `A` `must_end`、`W` `ready_means` | 例 |
| **接続** | | |
| 本文を最後まで読むか、応答のあとに閉じる（9112 9.3 節） | `A` `not_with_more`、`W` `next_after_all_said`、`T` `try_keepalive.sh` | 全・試験 |
| 頼まれた順に応答する（9112 9.3.2 節） | `W` `next_after_all_said`・`starts_empty` | 全 |
| `close` を受け取ったら、応答のあとに閉じ、次のリクエストに応じない（9112 9.6 節） | `G` `asked_to_close`・`close_among_others`・`one_of_two`、`W` `can_ask_to_close` | 例 |
| `close` を送ったら、次のリクエストに応じない（9112 9.6 節） | `A` `whole_pages`・`whole_errors`、`T` `try_keepalive.sh` | 全・試験 |
| 途中で切れたリクエストには応じず、閉じる（9112 6.3 節） | `W` `unready_gets_408`、`T` `try_web_file.sh` | 全・試験 |
| **応答** | | |
| GET と HEAD に対応する（9110 9.1 節） | `A` `home_is_served`・`head_like_get` | 例 |
| HEAD には本文を付けない（9110 9.3.2 節） | `A` `head_of_health`・`head_of_nowhere`、`W` `no_body_for_head` | 例 |
| HEAD の `Content-Length` は GET と同じ（9110 8.6 節） | `A` `head_like_get`、`F` `tagged_head_then_contents` | 全 |
| 405 には `Allow`（9110 15.5.6 節） | `A` `whole_pages` | 例 |
| 2xx・3xx・4xx に `Date` を付ける。時計が読めなければ付けない（9110 6.6.1 節） | `T` `try_web_file.sh` | 試験 |
| `Date` は、応答を作るときの時刻に近い（9110 6.6.1 節） | `W` `says_after_hearing`（受信を終えた直後に、この接続で時計を読む）、`T` `try_web_file.sh`（その値を書く） | 全・試験 |
| 日付は IMF-fixdate で書く（9110 5.6.7 節） | `httpd/parts/dates/proofs/Meaning.antt` の `in_the_rfc`・`each_month`・`leap_years`・`the_ends` | 例 |
| 304 には、200 と同じ `ETag` と `Cache-Control`（9110 15.4.5 節） | `F` `whole_304`・`whole_200` | 例 |
| 206 には `Content-Range` と、200 と同じヘッダー（9110 15.3.7 節） | `F` `whole_206`・`whole_200`・`range_is_inclusive` | 例 |
| **条件と範囲** | | |
| `If-Match` は強い比較、`If-None-Match` は弱い比較（9110 13.1 節） | `A` `weak_or_strong` | 例 |
| `If-None-Match` に合えば GET・HEAD に 304、合わなければ 200（9110 13.1.2 節） | `T` `try_web_file.sh` | 試験 |
| `If-Match` に合わなければ、頼まれたことをしない。ほかの条件より先に見る（9110 13.1.1 節・13.2.2 節） | `T` `try_web_file.sh` | 試験 |
| `If-None-Match` があれば `If-Modified-Since` を、`If-Match` があれば `If-Unmodified-Since` を無視する（9110 13.1.3 節・13.1.4 節） | `G` `since`・`not_since` | 例 |
| 読めない日付と、2 つ以上ある `If-Modified-Since` を無視する（9110 13.1.3 節） | `G` `since`、`T` `try_web_file.sh` | 全・試験 |
| `If-Unmodified-Since` の日付より後に変わっていたら、頼まれたことをしない（9110 13.1.4 節） | `T` `try_web_file.sh` | 試験 |
| `Last-Modified` を `Date` より後にしない（9110 8.8.2.1 節） | `T` `try_web_file.sh` | 試験 |
| 条件がなければ 2xx 以外になる応答では、条件を無視する（9110 13.2.1 節） | `W` `conditions_only_when_sendable` | 全 |
| `If-Range` が合わなければ `Range` を無視する（9110 13.1.5 節） | `A` `weak_or_strong` | 例 |
| 知らない単位の範囲と、GET 以外の `Range` を無視する（9110 14.2 節） | `A` `ranges_ignored`、`W` `head_is_whole` | 例・全 |
| 範囲の大きな数で桁あふれしない（9110 14.1.2 節） | `A` `ranges_ignored` | 例 |

## 満たしていない SHOULD の主なもの

- 1 行目の前の空行を読み飛ばす（9112 2.2 節）。400 を返す。
- request line は 8000 bytes まで受け付ける（9112 3 節）。リクエスト全体で 4096 bytes まで。
- 知らないメソッドには 501（9110 9.1 節）。`/` では 405、file では 404 を返す。GET と HEAD 以外で file を指したときも、405 でなく 404 になる。
- HTTP/1.2 のような新しい minor version は、1.1 として扱う（9110 6.2 節）。400 を返す。HTTP/1.0 も断る。
- `Last-Modified` を送る（9110 8.8.2.1 節）。`web_file` の file では送る。`epoll`・`web` では送らない。

## この表で分かること・分からないこと

- 満たしている要件にも、最初は補題のないものがあった。`Allow`、状態行、拡張子ごとの `Content-Type`、304 と 206 のヘッダーなどで、
  綴りを間違えても、どの補題も落ちなかった。応答の全体を 1 行ずつ書いて突き合わせる補題（`whole_*`）を足し、文字列も `tools/weaken_specs.py` で変えるようにした。
- 「例」の要件は、挙げた形でしか確かめていない。
- 補題が要件の意味を正しく写しているかは、人が読んで判断した。
