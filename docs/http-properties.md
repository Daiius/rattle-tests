# HTTP server として一般に求められる性質と、ここで確かめた範囲

`httpd/servers/epoll`（状態機械。2027-01-03 に消した。git の tag `epoll-server` にある）と `runtime/servers/web`（`async fn`）について、
HTTP server に一般に求められる性質（RFC 9110・9112、slowloris などの既知の攻撃、nginx の既定の制限）を並べ、
それぞれを**どこまで確かめたか**で分けた。確かめたのは commit `3237c1496` の Rattle（2026-12-20〜21）。
根拠の名前は、各 README と `specs/`・`proofs/` にある。
いまの本体は `httpd/servers/web_file` で、違いがある行は補足に書いた。
RFC の MUST を 1 つずつ突き合わせた表は [rfc-requirements.md](rfc-requirements.md) にある。

| 記号 | 意味 |
|---|---|
| ✅ 証明 | 契約と証明で示した。壊した版が拒否されることも確かめた |
| 🟡 前提つき | 証明したが、kernel・時計など、証明の外にあるものが正しく動くことを前提にしている |
| 🧪 試験だけ | 証明はしていない。動かして確かめた |
| ⬜ 未対応 | 作っていない、または弱点として残っている |

## リクエストの受け取り

| 性質 | epoll | web | 根拠・補足 |
|---|---|---|---|
| 文法どおりのものだけ受け付ける（RFC 9112 の request-line・header） | ✅ | ✅ | `request/specs/Grammar.antt`。文法そのものは、例 122 件の一覧と突き合わせた。RFC で許される小文字のメソッドなどは、あえて断る |
| リクエストの区切り方が 1 通り（request smuggling の入り込む場所がない） | ✅ | ✅ | `only_one`、`same_boundaries`。chunked も含む。`Content-Length` と `Transfer-Encoding` の両方と、2 つの `Content-Length` は断る |
| 前段の proxy も同じ場所で区切ること | 🧪 | 🧪 | 証明したのは自分の読み方が 1 通りであることだけ。Node.js の llhttp とは、約 43 万件で違う区切り方がなかった（`httpd/examples/`）。ほかの実装とは比べていない |
| request line・header・本文の大きさの上限（414・431・413） | ✅ | ✅ | 4096 bytes まで |
| 受信の timeout（slowloris） | 🟡 | 🟡 | 時計の値が 10 秒に達したら、もう読まない。web は最初の bytes から 10 秒で、少しずつ届いても計り直さない（`in_time`）。時計が進むことは前提 |
| `Expect: 100-continue` | ✅ | ✅ | 本文を待たずに最終の応答を返して閉じる（`answers_expecting`）。100 は送らない |

## 応答

| 性質 | epoll | web | 根拠・補足 |
|---|---|---|---|
| 応答はそのリクエストだけで決まり、ほかの接続のものが混ざらない | ✅ | ✅ | file descriptor の番号ではなく、accept から close までの区間で区別する |
| `Content-Length` と本文の長さが一致する | ✅ | ✅ | `reads_back` |
| HEAD は、GET の応答から本文だけを除いたもの | ✅ | ✅ | `head_like_get`。読み終える前に断るとき（400・408・414・431）も、`HEAD ` で始まっていれば付けない（`no_body_when_refusing`） |
| 送信の timeout（応答を読まない client） | 🟡 | 🟡 | 受信と同じく、時計が前提 |
| 応答に、正しい形の `Date` を付ける | ⬜ | ⬜ | `servers/web_file/` は対応した。値は、その接続で実際に読んだ日時の時計のもの。時計が合っていることは前提 |
| 応答が client に届くこと | ⬜ | ⬜ | 分かるのは kernel に渡したところまで |
| 大きすぎるリクエストを断ったあと、応答を読める（lingering close） | ⬜ | ⬜ | 読み残しのまま閉じるので、client に RST が届くことがある。`servers/web_file/` は対応した（2 秒・8 MiB まで読み捨てる） |

## file の配信

| 性質 | epoll | web | 根拠・補足 |
|---|---|---|---|
| `public/` の外を開かない（path traversal） | ✅ | ✅ | `stays_inside`、`only_public`。名前に `/`・`..`・NUL が入らない |
| `%2e%2e%2f` などの符号化を使った traversal | ✅ | ✅ | 復号は 1 回だけで、検査は復号した後の path で行う（`still_untouched`） |
| symlink をたどらない | 🟡 | 🟡 | 証明したのは `RESOLVE_NO_SYMLINKS`・`RESOLVE_BENEATH` を必ず渡すことまで。守るのは Linux |
| 開いた file を 1 回ずつ閉じる（fd leak がない） | ✅ | ✅ | `balanced`、`all_closed`。読み取りに失敗したときも閉じる |
| 返す中身は、実際に読んだ bytes そのもの | ✅ | ✅ | 途中で失敗したものを 200 で返さない |
| 変わっていない file を送り直さない（`ETag`・304） | ⬜ | ⬜ | `servers/web_file/` は対応した。`If-Modified-Since` でも 304 を返す。304 と 200 の使い分けは `try_web_file.sh` で確かめる。印は大きさと更新時刻なので、印が同じなら中身も同じことは前提 |
| file の一部だけを返す（`Range`・206・416） | ⬜ | ⬜ | `servers/web_file/` は対応した。206 の本文が、頼まれた範囲そのものであることを証明した（`partial_page`、`adds_up`）。範囲は 1 つだけで、複数なら全体を返す。`If-Range`・`If-Match`・`If-Unmodified-Since`（412）も見る |
| 普通の file 以外（FIFO など）を避ける | ⬜ | ⬜ | web の試験で、FIFO が空の 200 になった。`servers/web_file/` は fstat で確かめて 404 にする（`CanSend`） |
| file の読み取りで全体が止まらない | ⬜ | ⬜ | 1 スレッドなので、disk が遅いと止まる。nginx は `aio threads` で避けられる |

## 資源の上限と公平さ

| 性質 | epoll | web | 根拠・補足 |
|---|---|---|---|
| 同時接続数の上限 | ✅ | ✅ | 32 本。開いている fd は 33 個まで（`at_most_33`） |
| 1 本の接続で応じるリクエスト数の上限（nginx の `keepalive_requests`） | ✅ 100 | ✅ 1000 | 最後の応答で `Connection: close` を伝える |
| 1 本の接続の長さの上限（nginx の `keepalive_time`） | ⬜ | ✅ | web は 1 時間（`starts_young`）。`servers/web_file/` は、応答を 100 個までに限り（`try_keepalive.sh` で確かめる）、受信と送信も 10 秒ずつなので、およそ 2,000 秒までになる |
| 次のリクエストを待つ時間の上限（idle timeout） | 🟡 | 🟡 | 10 秒 |
| keep-alive の接続で、ほかの client を締め出さない | ✅ | 🟡 | epoll は、並んでいる接続があれば遊んでいる接続を閉じる（`Yields`）。web は idle timeout で空くだけ |
| 1 つの接続が、ほかの接続を待たせ続けない | 🧪 | ✅ | web は 1 つの番の system call が 67 回まで。epoll は、上限はあるが番は EAGAIN まで続く |
| 待つ長さそのもの（latency の上限） | 🧪 | 🧪 | web の最初の版では、1 本が送り続けると、ほかの接続が 2.8 秒待った。番の上限を入れた後は、最大 205 μs |
| client ごとの接続数の上限（nginx の `limit_conn`） | ⬜ | ⬜ | 1 つの client が 32 本を全部使える |

## 終わり方とログ

| 性質 | epoll | web | 根拠・補足 |
|---|---|---|---|
| panic しない | ✅ | ✅ | |
| SIGTERM で、処理中の接続を終えてから止まる | ✅ | ⬜ | `Wakes`・`IsDraining`・`leaves_nothing`。いつか終わることは証明していない |
| アクセスログに偽の行や端末の制御文字を入れられない（log injection） | ✅ | ⬜ | `one_line`。表示できない文字は `?` にする。`servers/web_file/` も同じ |
| ログに Cookie などの header を残さない | ✅ | ⬜ | 残すのは 1 行目だけ。`servers/web_file/` も同じ |
| ログの書き込みで server が止まらない | ⬜ | ⬜ | stdout の pipe が詰まると、全体が止まる |

## 証明の外にあるもの

| 性質 | 状態 | 補足 |
|---|---|---|
| いつか応答する・いつか終わる（liveness） | ⬜ | 証明したのは「起きてはいけないことが起きない」ほうだけ。待っているだけの server も約束には反しない |
| 速さ | 🧪 | `GET /` の 1 往復が約 15 μs、64 KB の file が 0.92 ms。`TCP_NODELAY` を付ける前は 44 ms だった（Nagle's algorithm と delayed ACK） |
| kernel・epoll・時計の正しさ | 前提 | 「EAGAIN の後、読めるようになれば知らせが来る」なども前提 |
| Rattle 自身（compiler の frontend、AnTT の kernel、runtime） | 前提 | Rattle の README によれば、既知の穴がある |
| TLS | 対象外 | |

## 表から言えること

- **証明できたのは、「入力をどう解釈し、何を返し、何に触るか」の性質。** parse・path・fd・接続の分離は、
  どれも入力の bytes と system call の記録だけで書けるので、契約に載せやすい。
- **時間が関わる性質は、「時計が進めば」という前提つき**になる。証明できるのは「時計の値を見て、正しく打ち切る」ところまで。
- **速さと、待たせないことは、証明しなかった性質のほうから問題が見つかった。** 2.8 秒の待ちと 44 ms の遅れは、
  どちらも証明がすべて通った後に、動かして見つけた。証明は、仕様に書いたことしか見つけてくれない。
- 残っている ⬜ の多くは、nginx が設定で用意している制限（`limit_conn`、`aio threads`、lingering close）にあたる。
