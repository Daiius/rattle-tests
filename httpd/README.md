# 性質を証明した小さな HTTP サーバー（実験）

`servers/` の crate だけが実行ファイルになる。`parts/` は、それが使うライブラリで、単独では動かない。

### 実行ファイル（`servers/`）

**server は `web_file/` の 1 つ。** 新しい機能はここだけに足す。

| フォルダー | 待ち受け | 接続の扱い |
|---|---|---|
| `web_file/` | 127.0.0.1:18085 | 1 スレッドで 32 本まで並行して処理する。keep-alive、timeout、アクセスログ、正常な終了がある。接続 1 本の会話を `async fn` で書く。接続は std の `Connection`、file は `File` として扱う。file のほかに、利用者ごとの note を返し、login と logout ができる。**fork した Rattle の std が要る**（下の節） |

ほかの 2 つは、証明の書き方の見本として残している。

| フォルダー | 何の見本か |
|---|---|
| `epoll/` | 待ち方の正しさ（知らせのあった接続を必ず進める、並んでいる接続を忘れない、全部が待ちのときだけ眠る）まで証明した server。127.0.0.1:18082 で動く。会話を手で書いた状態機械にして、待ちで止まったときに何をしたかを呼ぶ側に伝えている。`async fn` では、いまの Rattle の契約でこれを伝えられないので、`web_file/` では証明していない |
| `replay/` | `parts/notes` の契約を使う側の例。頼みの列に応じ、1 人が受け取る応答を集める。通信はしない |

その前に作った 3 つ（1 リクエストで終わる `server/` と `no_heap_parts/`、1 本ずつ処理する `listener/`）は、2026-12-30 に消した。git の履歴にある。

### ライブラリ（`parts/`）

| フォルダー | 役目 |
|---|---|
| `request/` | リクエストの読み取り |
| `files/` | file を 1 つ読んで応答を作る |
| `answers/` | 読み取った結果から、どの応答を返すかを決める。system call は使わない |
| `dates/` | HTTP の日付の書き方と読み方、応答に `Date` と `Last-Modified` の行を入れるところ。`web_file/` が使う |
| `clock/` | 時計の読み方と、時間切れの決め方 |
| `talk/` | **接続 1 本の会話の約束**（実行するコードはない）。`epoll/` がこれを満たす |
| `journal/` | アクセスログの 1 行を組み立てる。`epoll/` と `web_file/` が使う |
| `connection/` | `epoll/` が使う、接続 1 本の状態機械。keep-alive とアクセスログもここ |
| `notes/` | 利用者ごとの note を預かり、自分の note だけを見せる。通信はしない。使うのは `servers/web_file` と `servers/replay` |
| `keys/` | 利用者と token の表を、file の中身から作る。file は開かない。使うのは `servers/web_file` |
| `replies/` | `notes` の応答を、HTTP の byte 列にする。通信はしない。使うのは `servers/web_file` |
| `asks/` | リクエストを `notes` への頼みに変える。通信はしない。使うのは `servers/web_file` |
| `logins/` | 誰が何で名乗っているか（token か cookie か）と、`/session` への頼みと応答。通信はしない。使うのは `servers/web_file` |
| `sessions/` | 始まっていて、まだ終わっていない session の表。通信はしない。使うのは `servers/web_file` |

依存の向き（矢印の先を使う。ほかの部品を通して届くものは省いた）:

```
servers/epoll ─→ connection ─→ talk ─→ answers ─→ files ─→ request
                     │          └───→ clock
                     └────→ journal ─→ request
servers/web_file ─→ answers ─→ files ─→ request
                ├─→ dates
                └─→ ../runtime/parts の listening ─→ tasks
```

`../runtime/` からは、`servers/web` が `answers`・`files`・`request` を、`parts/server` が `clock` を使う。

### そのほか

- [`models/`](./models/README.md) 実装の前に、law を小さな model で試したもの（note の API、login、OAuth の client）。実装の保証ではない
- `examples/` リクエストの例の一覧と、文法・parser・別の実装との突き合わせ（下の節）
- `../tools/weaken_specs.py` 約束を 1 か所ずつ間違えさせ、`proofs/Meaning.antt` などの補題が気付くかを見る（下の `web_file` の節）。
  `request` だけは `proofs/Guarantee.antt` の具体例で試す。文法と計算方法の両方が使う定義（文字の集まりなど）を間違えても、2 つが食い違わないことの証明は落ちないため。
  1 つの crate で数秒〜2 分、全部で約 6 分。約束か補題を変えたら動かす
- `broken/` わざと壊した版。`../check.sh httpd` が、すべて拒否されることも確かめる
- `public/` 配信する file の見本
- `../check.sh httpd` 証明を検査してビルド（失敗すれば実行ファイルはできない）
- `./try*.sh` ビルドしたものを動かして確かめる。`try_requests.sh`（リクエストごとの応答。111 項目）、`try_slow_client.sh`（送信の timeout）、`try_epoll.sh`（`epoll` の並行動作）、`try_keepalive.sh`（keep-alive）、
  `try_stop.sh`（`epoll` と `web_file` の正常な終了）、`try_log.sh`（`epoll` と `web_file` のアクセスログ）、`try_web_file.sh`（`web_file` の並行動作・timeout・`ETag`・`Range`・`Date`・`Last-Modified` と日付の条件）、`try_notes.sh`（`web_file` の note の API。25 項目）、`try_keys.sh`（`web_file` が正しくない token の表を断ること。19 項目）、`try_session.sh`（`web_file` の login・logout と cookie。26 項目）、`try_histories.py`（login・logout・note の操作の列を自動で作り、model と `web_file` の応答を比べる）。どれも 1 分以内に終わり、並べて実行できる。
  `try_requests.sh` と `try_slow_client.sh` は `web_file` を試し、引数に `epoll` を付けるとその版を試す。`try_keepalive.sh` は逆で、`web_file` を付ける
- `bench/bench.py` `epoll`・`web`（`../runtime/`）・`web_file`・nginx の速さを、同じ条件で測る。ほかの処理が動いているときは測らない。結果は `bench/README.md`。
  応答の量のほか、次の仕事量の違いがある: nginx は `Date`・`Server` の header を付け、`web_file` は `Date` を付ける。`epoll` と `web_file` はアクセスログを書く（捨て先は `/dev/null`）。

何を保証するかは、下のそれぞれの節に書く。どの版にも含まれないもの: TLS、処理時間、Linux の正しさ、ランタイム自身のシステムコール
（メモリ・スレッド・起動と終了）、仕様に書いていない性質。どの版も、公開環境では使わない。

## 標準ライブラリの部品と、証明できる性質

**呼び出す側の証明で使えるのは、呼び出し先の契約に書かれたことだけ**で、中身は見えない
（`../rattle/rattle/docs/BY_HAND.md` の "A call sees only its callee's contract"）。
実装が実際には満たしている性質でも、契約になければ利用できない。外から契約を足す機能は、
調べた範囲（2026-12-20、コミット 3237c1496）では見つからなかった。

`std::net` の `TcpListener` / `TcpStream` がこれに当たる。
（もう 1 つの困り方と、欲しい言語機能は [`docs/library-contracts.md`](../docs/library-contracts.md) にまとめた。）

- 契約にあるのは、読み書きしたバイト数の上限など。「どの接続で、どの呼び出しをしたか」はない。
- `#[unconfined]` なので、`always io` などの約束を付けた関数からは呼べない。`drop` も同じ。
- 中身は `accept4`、`read`、`sendto`、`close` などの薄い包みである。

より強い性質が要るときは、次の順に考える。

1. 契約の付いた版がすでにないか探す（ファイルなら `fs::logged::Logged`。ソケット版は見つからない）。
2. 1 段下の部品の契約で足りないか見る（`std::os::linux::*`、`io::read`、`io::write_all`）。
3. 必要な部分だけを写し、契約を付けた自分の型を作る。元のファイルとコミットを書き残す。

自分の型では、閉じる処理を `Drop` ではなく `fn close(self)` にする。`Drop` のない型は使い切る必要があり、
閉じ忘れも二重に閉じる誤りもコンパイルエラーになる（試作で確認済み）。`Rc` の循環や `static` に残すことは防げない。


## `parts/request/`: リクエストの読み取り（ライブラリ）

1 行目（`GET /path?query HTTP/1.1`）とヘッダーを読み、メソッドと request target、リクエスト全体の長さ（本文を含む）を返す。
`servers/` の版が使う。**約束を知るには `parts/request/specs/Grammar.antt` を読む。** 結論は一番下の `Request` にある。
言葉の定義は、ヘッダーの形が `Headers.antt`、`Host`・`Content-Length`・`Transfer-Encoding` の値が `Fields.antt`、chunked の本文が `Chunked.antt`。

保証すること:

- 読み取れたなら、入力は文法どおりの形をしている。読み取れないなら、どう区切ってもその形ではない。
- 区切り方は、ヘッダー、本文の始まり、全体の長さも含めて 1 通りしかない（`parts/request/lemmas/Meaning.antt` の `only_one`）。
- 全体が届いていれば、後ろに何が続いても読み方は変わらない（同じファイルの `longer`）。
  chunked の途中では全体の長さが決まらないので、「いちばん短く終わったときの長さ」を返す。必ず今あるものより長い。
- `expects` は、client が本文を送る前に返事を待っているか（`Expect: 100-continue`）を答える。
- どんな入力でもパニックせずに終わる。システムコールは呼ばない。
- `names_tag` は、`If-None-Match` にその印（`ETag`）があるかを答える（`specs/Tags.antt`）。いくつかの行に分かれていても、`W/` が付いていても読む。`*` は、値の全体が `*` のときだけ「何でもよい」と読む。
- `lacks_tag` は、`If-Match` があるのにその印がないかを答える。こちらは `W/` の付いた印を、どれとも同じとみなさない。
- `modified_since`・`unmodified_since` は、`If-Modified-Since`・`If-Unmodified-Since` の値を返す（`specs/Dates.antt`）。日付として読むのは `parts/dates/`。
- `bearer` は、`Authorization: Bearer token` の token を返す（`specs/Bearer.antt`）。`Authorization` がちょうど 1 つで、`Bearer` のあとが 1 語のときだけで、
  同じ token が 2 回書いてあっても断る。token が誰のものかは、ここでは決めない。
- `body` は、届いた byte 列から本文を切り出す（`specs/Body.antt`）。**返すのは文法でいう本文とちょうど同じで、後ろに届いた次のリクエストは混ざらない**
  （`lemmas/Body.antt` の `body_is`）。chunked の本文は区切りが混ざっているので返さない。
  それぞれ `If-None-Match`・`If-Match` があれば、そちらが優先なので返さない。2 つ以上あるときも返さない。
- `asks_range` は、リクエストが頼んでいる範囲を答える（`specs/Ranges.antt`）。扱うのは `bytes=5-9`・`bytes=5-`・`bytes=-5` の形の、1 つの範囲だけ。
  複数の範囲、形の崩れたもの、2 つある `Range`、`If-Range` がいまの印と違うものは、「頼まれていない」とみなす（全体を返してよいことになっている）。

文法の決まり:

- 1 行目: メソッドは英大文字と `-`、request target は `/` か `http://host` で始まる目に見える ASCII 文字、version は `HTTP/1.1` だけ。
- ヘッダー: `名前:値` と CRLF。名前は RFC 9110 の token、値はタブ以外の制御文字を含まない。
- `Host` はちょうど 1 つ。名前の大文字と小文字は区別しない。最後に空行が要る。
- `Host` の値は空でなく、ホスト名・IP アドレス・ポートに使う文字だけでできている。
- `Content-Length` は 0 個か 1 個。値は数字だけで、10^15 以下。なければ本文の長さは 0。
- `Transfer-Encoding` は 0 個か 1 個で、値は `chunked` だけ。`Content-Length` と両方あれば断る。本文の終わりの決め方が 2 通りになるのを避けるため。
- chunked の本文: 長さは 16 進で 10^15 程度まで。行の終わりは CRLF だけ。`;` から後ろの拡張は、形を確かめずに読み飛ばす（改行などの制御文字は通さない）。trailer はヘッダーと同じ形で、捨てる。

保証しないこと・しないと決めたこと:

- **`Host` の値は文字を見るだけ。** `a:b:c` や `[[` のような、並びがおかしいものは通る。自分宛てかどうかも見ない。
- **本文が届いているかは見ない。** 返すのは宣言された長さで、届いたかどうかは使う側が確かめる。
- 同じ値の `Content-Length` が 2 つある場合も断る。RFC では 1 つにまとめてもよいとされている。
- `%2F` などの復号や、`..` の整理はしない。request target は受け取ったバイト列のまま（復号は `parts/answers/` がする）。
- `HTTP/1.0`、`https://` で始まる request target、`OPTIONS *` は断る（400）。小文字などを含むメソッドも、RFC では許されるが断る。

`broken/request_*` は、読み取りをわざと壊した 54 件。甘すぎるものだけでなく、厳しすぎるものも拒否される。
`parts/request/`・`parts/answers/`・`parts/files/`・`parts/clock/`・`parts/dates/`・`parts/connection/`・`parts/journal/`・`servers/epoll/`・`servers/web_file/` を変えたら `./make_broken.py` で作り直す。
忘れると、壊した箇所と関係のない理由で拒否されてしまうので、`check.sh` は、古いままなら検査せずに止まる。

## `examples/`: 文法そのものの書き間違いを探す

「parser は文法のとおり」は証明してあるが、**文法を書き間違えていても、その証明は通る**。そこで、証明の外から確かめる。

`examples/requests.txt` に、リクエストの例 122 件と正しい答えを書いた。答えは、コードの動きからではなく RFC から書く。
RFC では許されるか、受け取る側に任されているが、ここでは断るものは `strict`、受け付ける義務があるのに対応していないものは `unmet`（今はない）として区別する。この一覧を 3 通りに使う。

| 確かめること | 方法 |
|---|---|
| 文法（`Request`）が、一覧の答えのとおりに読む・断る | `examples/make.py` が一覧から `proofs/Requests.antt` を作り、AnTT が計算する。`../check.sh httpd` で検査される |
| 動かした parser が、一覧の答えのとおりに答える | `examples/try.py` |
| 別の HTTP parser（Node.js の `llhttp`）と、同じ読み方をする | `examples/try.py`。一覧の例を 1 byte ずつ変えたものと、部品から組み立てたもの、合わせて約 43 万件。chunked なら、本文の終わりの位置まで比べる |

```sh
tools/bazel.sh build //httpd/examples && httpd/examples/try.py   # Node.js が要る。数秒で終わる
```

結果（2026-12-27、3 通りの seed）:

- 一覧は 122 件とも答えのとおりだった。
- 一覧の答えそのものを間違えていたことはある。absolute-form と chunked を「断ってよい」としていた（[`docs/rfc-requirements.md`](../docs/rfc-requirements.md)）。
- **両方が受け付けて、method・request target・全体の長さのどれかが違ったものは 0 件**だった。
- 片方だけが受け付けたものは、すべて理由が分かっている（`Host` を調べる、chunk の拡張の形を確かめない、llhttp が知らないメソッドを通す、など）。
  種類は `try.py` の `why_stricter`・`why_looser` にあり、当てはまらない違いが 1 つでもあれば失敗する。
- 以前、parser をわざと壊した 8 種類は、どれも見つかった。`Host` が 2 つあるものを通す誤りは、llhttp も通すので、一覧だけが見つけた。

分からないこと:

- llhttp と同じ所を同じように間違えていて、一覧にもないもの。
- 前段に置く proxy が llhttp と違う読み方をする場合。比べた相手は 1 つだけである。

## `parts/notes/`: 自分の note だけが見える（ライブラリ）

読むのは `specs/Lib.antt` の `answer`・`after` と、`lemmas/Alone.antt` の `alone`、`lemmas/Useful.antt` の文。

**ほかの人の頼みと note を全部取り除いても、自分が受け取る応答は変わらない**（`alone`）。note の表や頼みの列がどんなものでも成り立つ。
日本語の law から始め、わざと間違えた小さな model で law の抜けを探してから、specs に移した。

| law | どこで言っているか |
|---|---|
| 知らない token には、note によらず同じ応答を返し、何も変えない | `stranger_learns_nothing` |
| 自分の note が同じなら、応答も、そのあとの自分の note も同じ | `same_answer`・`same_after` |
| ほかの人の頼みは、自分の note を変えない | `others_leave` |
| 一覧は自分の note の全部を、追加した順に返す。番号は自分の note の中で数える | `answer`（`respond` の契約） |
| 追加は、2048 byte を超えるか、自分の note が 100 個なら断り、それ以外は必ず成功し、本人の一覧の最後に送ったとおりの 1 件だけが増える | `answer`・`after`（同上）、`accepted`・`too_long`・`full`・`kept` |
| 追加のほかは、表を変えない | `after`（同上） |
| 本人とみなすのは、全部の byte が一致する token を持つ人だけ。表にある token は、必ず誰かのものと分かる | `holder` の契約、`only_by_token`・`known_token` |

`Authorization` の読み方は `parts/request` の `bearer` の契約で言う。

同じ token が 2 回出る表や短い token を断ることは、表を作る `parts/keys` が受け持つ（下の節）。
応答が token の中身を映さないことは、`respond` も `parts/replies` も token を受け取らないことから分かるが、補題にはしていない。

述べないこと:

- **`respond` に渡す `caller` が、`holder` の答えであること。** 使う側が別の番号を渡せば、その人の note が見える。`web_file` では、その契約（`IsNoteAnswer`）が言う。
- 応答までの時間、メモリ不足で止まること、盗まれた token、server を動かす人から見えること。

壊した版は 11 件（`broken/notes_*`）。specs のほうを 1 か所ずつ間違えさせる `../tools/weaken_specs.py notes` では、9 か所すべてに補題が気付く。
`Alone.antt` だけのときは 7 か所に気付かず、token の持ち主を取り違える specs も通っていた。`Useful.antt` はそれを塞ぐために足した。

## `parts/keys/`: 利用者と token の表（ライブラリ）

`番号 token` を 1 行に 1 つ書いた file の中身（byte 列）を読み、表にする。**1 行でも正しくなければ、全体を断る。**

契約は、読み方ではなく、受け入れた表が満たすことだけを言う（`specs/Lib.antt`）。読み方を AnTT でもう一度書くと、コードと同じ勘違いをしても証明が通ってしまうため。

- file に書いてあるのは、ちょうどこの表だけ（`IsTable`）。読み飛ばした行はない。
- token はどれも 32 文字以上で、空白と制御文字を含まない（`AreSound`）。
- **1 つの token は 1 人だけを指す**（`HasOneOwner`）。1 人が 2 つの token を持つのはよい。
- 同じ中身から、違う 2 つの表は作れない（`lemmas/Only.antt` の `same_table`）。

述べないこと: 正しい file を必ず受け入れること（`try_keys.sh` で確かめる）。token が推測しにくい値であること。長さしか見ないので、`a` が 32 個でも通る。

壊した版は 5 件（`broken/keys_*`）。

## `parts/replies/`: note の応答を HTTP の形にする（ライブラリ）

読むのは `specs/Lib.antt` の `start_of`・`body_of`・`page`。応答の全文の例は `proofs/Meaning.antt` にある。

| 応答 | 状態 | 本文 |
|---|---|---|
| 知らない token | 401（`WWW-Authenticate: Bearer`） | 決まった文。token がないときと違うときで変えない |
| 一覧 | 200 | 1 件ごとに `長さ`、改行、中身、改行。中身に改行があっても区切りを取り違えない |
| 1 件 | 200 | 送られたとおりの byte 列 |
| 追加した | 201（`Location: /notes/番号`） | 番号。本人の note の中で数えたもの |
| ない・多すぎる・長すぎる | 404・409・413 | 決まった文 |
| その場所ではできない | 405（`Allow` に、できるもの） | 決まった文 |
| 本文の長さが分からない（chunked） | 411 | 決まった文 |

- **自分の note が同じなら、送る byte 列も同じ**（`same_bytes`）。知らない token に送る byte 列は、note にも頼みにもよらない（`stranger_bytes`）。
- 一覧の byte 列からは、元の note の列が 1 通りに決まる（`same_notes`）。
- どの応答にも `Cache-Control: no-store` がある（`never_stored`）。
- HEAD への応答に本文を続けると、GET への応答になる（`head_then_body`）。

述べないこと: note の中身が文字として正しいこと。ただの byte 列として預かり、`application/octet-stream` で返す。`Date` の行は、ここでは付けない。

壊した版は 8 件（`broken/replies_*`）。

## `parts/asks/`: リクエストを note への頼みにする（ライブラリ）

読むのは `specs/Lib.antt` の `spot_of` と `ask_at`。リクエストの例は `proofs/Meaning.antt` にある。

| path | `GET`・`HEAD` | `POST` | ほか |
|---|---|---|---|
| `/notes` | 一覧 | 本文を追加する。chunked なら 411 | 405 |
| `/notes/番号` | その 1 件 | 405 | 405 |
| `/notes/` の下のほかのもの | 404 | 404 | 404 |
| それ以外 | note の場所ではない（`None`。ほかのページか file） | 同左 | 同左 |

- **追加されるのは、文法でいう本文そのもの**（`adds_body`）。後ろに次のリクエストが届いていても混ざらない。
- path は `%` を復号したもので決めるので、`/%6eotes` も `/notes` と同じ場所になる。file として探されることはない。
- token がなければ、表のどれでも先に 401 になる。決めるのは `notes` の `respond` で、404 や 405 も note の応答の 1 つだからである。

述べないこと・しないと決めたこと:

- 正しくないリクエスト、大きすぎるリクエスト、本文がまだ途中のもの（`Expect: 100-continue` を含む）は `None`。400 や 413 は、token を見ずに `answers` が返す。
- 本文の種類（`Content-Type`）は見ない。どれも、ただの byte 列として預かる。

壊した版は 7 件（`broken/asks_*`）。

## `parts/logins/`: login と session を HTTP の上でどう表すか（ライブラリ）

読むのは `specs/Lib.antt` の `token_of`・`session_of`・`asked`・`login_page`・`page_of`。例は `proofs/Meaning.antt` にある。

| 頼み | 名乗り方 | 応答 |
|---|---|---|
| `POST /session`（login） | `Authorization: Bearer token` | 200 と `Set-Cookie: __Host-session=値`。値は 64 文字の 16 進数 |
| `DELETE /session`（logout） | cookie と `Sec-Fetch-Site: same-origin` | 200 と、cookie を捨てさせる `Set-Cookie` |
| `/session` へのほかの method | 問わない | 405 |

- **1 つのリクエストが、token と cookie の両方で名乗ったことにはならない**（`never_both`）。両方付いていれば、どちらでもないとみなす。session の cookie が 2 つあるときも同じ。
- **何かを変える頼みを cookie で名乗れるのは、`Sec-Fetch-Site: same-origin` がちょうど 1 つ付いているときだけ**（`only_from_here`）。browser は、どのページが送らせたリクエストにも cookie を付けうるため。
  この header は browser が付け、ページの側からは書き換えられない。足りなければ 403 ではなく「名乗っていない」とみなすので、応答は 401 になる。
- `GET`・`HEAD` では `Sec-Fetch-Site` を求めない。ほかの site からの読み出しは、`SameSite=Strict` で cookie が付かないことに頼る。
- cookie には `Secure`・`HttpOnly`・`SameSite=Strict` を付ける。`__Host-` で始まる名前は、ほかの host や暗号化していない接続からは置けない。

壊した版は 13 件（`broken/logins_*`）。

## `parts/sessions/`: session の表（ライブラリ）

- **終わった session は、同じ値で始め直さない限り、二度と通らない**（`lemmas/Ended.antt` の `stays_ended`）。どんな長さの操作の列でも成り立つ。
- 見つかった人の session は表にあり、増えるのは始めた 1 つだけ（`specs/Lib.antt` の `Finds`・`Begins`）。
- 1 人が同時に持てるのは 8 個まで。次の login で、その人の一番古いものが終わる。契約には書いていないので、`try_session.sh` で確かめる。

壊した版は 6 件（`broken/sessions_*`）。

## `parts/files/`: file を 1 つ読んで応答を作る（ライブラリ）

`servers/epoll/` が使う。`public/` の直下にある file を開き、全部読み、閉じて、応答を組み立てる。
**約束を知るには `parts/files/specs/Names.antt`（どの名前を許すか）と `Fetch.antt`（開いてから閉じるまで）を読む。**

保証すること:

- 開く path は `public/` + 名前。名前は 100 byte 以下で、英数字と `-` `_` `.` と空白と、ASCII でない文字（128 以上の byte）だけ。先頭は `.` ではない。
  つまり `/` も `..` も NUL も入らない（`parts/files/proofs/Meaning.antt` の `stays_inside`）。
- 読み取り専用で開く。`openat2` に `RESOLVE_BENEATH` と `RESOLVE_NO_SYMLINKS` を必ず付ける。
- 開けた file は、読み取りに失敗したときも含めて、ちょうど 1 回閉じる。
- 200 の本文は、今そこで読んだ file の中身そのもの。途中で失敗したものや、65536 byte 以上のものを 200 では返さない。
- `Content-Length` は本文の長さと一致する（`reads_back` が、書いた 10 進を読むと元の数に戻ることを示す）。
- 印（`ETag`）を付けた応答は、`web_file` だけが使う（`specs/Tags.antt`）。印は file の大きさと更新時刻を 16 進で並べたもので、
  **どちらかが 1 でも違えば、印も違う**（`proofs/Tags.antt` の `tells_apart`）。
- 一部だけを返す応答（206）の本文は、file の指定された範囲そのもの（`specs/Ranges.antt` の `partial_page`）。範囲は空でなく、file の中にある（`inside_of`）。
  **となり合う範囲をつなぐと 1 つの範囲になる**ので、分けて受け取っても元の中身に戻る（`proofs/Ranges.antt` の `adds_up`）。

保証しないこと・しないと決めたこと:

- **`public/` に何を置くか。** 置いた file は、名前の規則に合えば誰でも読める。hard link や bind mount で外の file を置いた場合も同じ。
- **symlink をたどらないことそのもの。** 証明したのは「たどるなという flag を必ず渡す」までで、守るのは Linux の仕事である。
- 読んでいる途中で file が書き換わったときの一貫性。前半が古く、後半が新しいことはありうる。
- 名前の分からない失敗の区別。権限がない、directory だった、読み取りに失敗した、はどれも 404 になり、記録も残らない。
- 名前が正しい UTF-8 かどうか。128 以上の byte は、並びを見ずに通す（Linux の file 名はただの byte 列なので、安全性には関わらない）。
- directory の階層は扱わない。`ETag` による再検証と `Range` は `web_file` だけが扱う。

`broken/files_*` は、わざと壊した 21 件。

## `parts/answers/`: どの応答を返すか（ライブラリ）

届いた bytes から、返す応答を決める。約束は `parts/answers/specs/Pages.antt`。下から読むとよい。

| 関数 | 答えること |
|---|---|
| `is_ready` | 応答できるところまで届いたか |
| `respond` | file 以外の応答（`/`、`/health`、400、404、405、413、414、431 など） |
| `wanted` | file を探すべきか。探すなら、その名前 |
| `file_response` | file を読んだ結果から作る応答 |
| `persists` | 応答のあとも、同じ接続で次のリクエストを待ってよいか |

### `%` の復号

約束は `parts/answers/specs/Paths.antt`（結論は `path_in`）。request target の `?` より前を、**1 回だけ**復号する。
`/` や `/health` との比較も、file の名前の検査も、**復号した後の path だけ**を見る。
検査してから復号すると、`%2e%2e%2f` が検査を通ってから `../` に変わってしまう。

保証すること（`parts/answers/proofs/Meaning.antt`）:

- `/%2e%2e%2fsecret`、`/%2Fetc%2Fpasswd`、`/%2eenv`、`/a.css%00.html` では、file system に触らない（`still_untouched`）。
- `%252e` は `%2e` という文字になるだけで、もう一度は復号しない。`%zz` や、途中で終わる `%2` は 404。
- 書き方が違っても、復号して同じなら応答も同じ（`same_path_same_answer`）。`/%68ealth` は `/health` である。
- `%` がなければ、何も変わらない（`unchanged`）。
- 100 byte を超える名前は、復号した後の長さで数えて断る。

保証しないこと: `+` を空白とみなすこと（path では、ただの `+`）。query の復号（今のページはどれも使わない）。

## `parts/dates/`: HTTP の日付（ライブラリ）

1970 年の初めからの秒数と、`Sun, 06 Nov 1994 08:49:37 GMT` のような日付を行き来する。`servers/web_file/` が使う。扱うのは 1970 年から 9999 年まで。

- `date` は、いまの書き方（IMF-fixdate）で書く。約束は `specs/Calendar.antt`（暦）と `Spelling.antt`（文字）。
- `read_date` は、古い 2 つの書き方（RFC 850・asctime）も読む（`specs/Reading.antt`）。**書き直して元と同じになるものだけを受け付ける**ので、ない日付や曜日の違う日付は読まない。
  2 桁の年は、下 2 桁が同じ年のうち、50 年先までに入る最も遅い年とみなす。`servers/web_file/` が、`If-Modified-Since` と `If-Unmodified-Since` を読むのに使う。
- `stamp` は、応答の 1 行目のすぐ後ろに `Date` の行を入れる（`specs/Stamping.antt`）。前に 37 bytes 空けて組み立てておき、動かすのは 1 行目だけ。
- `note` は、同じように `Last-Modified` の行を入れる。前に空けるのは 46 bytes。入れないときは、応答の全体を前へ動かす。
- **書いたものを読むと、必ず元の時刻に戻る**（`proofs/Again.antt` の `again`）。曜日・毎月の末日・うるう年・年の境目は、`proofs/Meaning.antt` の具体例で確かめる。

保証しないこと: うるう秒（`23:59:60`）は読まない。

## `servers/epoll/`: 1 スレッドで並行して処理する版

127.0.0.1:18082 で待ち受け、32 本までの接続を並行して処理する。返す応答は `parts/answers/`、1 リクエスト分の会話の約束は `parts/talk/` にある。
手で動かすときは、この `httpd/` で `../bazel-bin/httpd/servers/epoll/epoll`。stdout にアクセスログが出る。止めるには Ctrl+C（処理中のものを終えてから止まる）。

仕組み:

1. 接続ごとの途中経過（読んだ byte 列、応答、どこまで書いたか、始めた時刻）を、32 個の slot に置く。
2. socket は O_NONBLOCK なので、`read` と `write` は待たずに EAGAIN を返す。`parts/connection/` の `drive` は、
   進められるだけ進めて、EAGAIN になったら途中経過を slot に残して戻る。
3. 全部の slot が待ちになったら `epoll_wait` で眠る。起こされたら、知らせのあった slot を進め、空いた slot で accept する。
4. 眠るのは長くても 1 秒。起きるたびに、知らせのない slot も時間切れかどうかだけは見る。

約束は `servers/epoll/specs/Server.antt`（結論は `Serving`）、`parts/connection/specs/Waiting.antt`（待ちと終わりの見分け方）、
`parts/talk/specs/Conversation.antt`（1 リクエスト分の会話。結論は `Talk` と `IsOver`）、`parts/answers/specs/Pages.antt`（入力と応答の対応）の順に読む。

保証すること（`Serving`。どの時点でも成り立つ）:

- **接続ごとに記録を抜き出してつなぐと、`parts/talk/` の会話の約束を満たす。** 書いたものは、その接続で読んだ入力と、
  その接続のために読んだ file だけで決まる。ほかの接続のものは混ざらない。会話の約束は次のとおり。
  - 読むのは 4096 byte まで。それまでに読んだもので足りていれば、もう読まない。書き始めるのは、リクエストがそろったか、断ると決まったか、上限まで読んだか、時間切れになったあと。
  - **受信も送信も、全体の timeout は 10 秒。** read と write の前に毎回時計を読み、10 秒に達していたら、受信なら 408 を返して閉じ、送信なら書かずに閉じる。時計が読めなかったときも同じ。
  - file system に触るのは、リクエストが全部そろい、正しい形で、GET か HEAD で、名前が規則に合うときだけ。`/` と `/health` は組み込みのページのままで、file では置き換えられない。
  - 1 行目かヘッダーが正しくなければ 400、ページも file もなければ 404、組み込みのページへの GET と HEAD 以外なら 405。
    本文まで含めて 4096 byte を超えるなら、本文を待たずに 413。4096 byte 読んでも空行がなければ 431、1 行目も終わっていなければ 414。大きすぎる file は 500。
  - HEAD への応答は、同じ request target への GET の応答から本文だけを除いたもの（`parts/answers/proofs/Meaning.antt` の `head_like_get`、`parts/files/proofs/Meaning.antt` の `head_then_contents`）。
- 番の途中なのは、いつも 1 つの slot だけ。番が終わると、その接続は待ちになったか、1 回だけ閉じられたかのどちらか。
- **`epoll_wait` で眠るのは、開いている接続がどれも待ちのときだけ**（`servers/epoll/proofs/Meaning.antt` の `all_wait`）。
  待ちとは、今の段階の読み書き（受信中なら read、送信中なら write）を試して EAGAIN だった、ということ。
- **`epoll_wait` が知らせた接続は、次に眠るまでに必ず進める**（`Handles`）。その番の中で読み書きを試して EAGAIN を受け取るか、閉じるか。
- **並んでいる接続を残したまま、空いた slot があるのに眠ることはない**（`MaySleep`）。新しい接続の知らせも忘れない。
  例外は、accept が EAGAIN 以外で失敗したとき（file descriptor が足りないなど）。このときは眠り、次に起きたときにまた試す。
- 待ちになっただけの接続は閉じない。閉じるのは、「閉じる」と伝えた応答を全部書いたか、切断かエラーか、送信が時間切れになったか、
  epoll に登録できなかったか、次のリクエストがまだ届いていないとき（keep-alive の節）だけ。
- 開いたままの file descriptor は、番の合間では埋まっている slot の数とちょうど同じで（`open_at_rest`）、
  どの時点でも 33 個まで（`at_most_33`。接続 32 と file 1。待ち受け用と epoll 用の 2 つは数に入れていない）。
- file を開いたまま待ちにならない。file は 1 つの番の中で開き、読み、閉じる。
- 空いていない slot では受け付けない。パニックしない。終わり方は「正常な終了」の節にある。

保証しないこと（動作試験で確かめただけのもの）:

- epoll が正しく知らせること、登録の flag（`EPOLLIN | EPOLLOUT | EPOLLET`）で足りること。証明したのは、その値を渡すことまで。
- 公平さ。1 つの番は、EAGAIN になるまで続く。上限はあるので（1 リクエストは受信 4096 byte と送信 64 KB 余り、1 本の接続で 100 リクエスト）
  いつまでも続きはしないが、どれだけ待つかは言えない。
- file の読み取りで全体が止まらないこと。普通の file は O_NONBLOCK を付けても待たされる。tokio は別スレッドに任せ、nginx も thread pool に任せられる部分である。
- 時間切れの正確さ。9〜10 秒に達したことに、起きたときに気づく。眠りは 1 秒までなので、長くても 11 秒ほどになる。
- 33 本目からの client が待つ長さ。slot が空くまで、kernel の待ち行列（128 本まで）で待つ。
- いつか応答すること。待っているだけ、という状態も約束に反しない。
- 応答が client に届くこと。計っているのは kernel に渡し終えるまでの時間である。読み残しがあるまま閉じると、相手には RST が見えることがある。
- 時間切れで送信を打ち切ったことを client に伝えること。client は `Content-Length` より短いことで気づく。
- 読みすぎないこと。最後の 1 回の読み取りで、次のリクエストまで届くことはある。その分は捨て、必ず `Connection: close` を付けて閉じる。

### keep-alive

1 本の接続で、続けてリクエストを受ける。約束は `parts/connection/specs/Waiting.antt` の `Conversation`。

保証すること:

- 応答はリクエストごとに 1 つで、その回に読んだものだけで決まる。前のリクエストのものは混ざらない。
- **続けると伝えた（`Connection: close` を付けなかった）ときだけ続け、閉じると伝えたときは必ず閉じる。**
- 続けるのは、リクエストが正しく、`Connection` の値が `keep-alive` だけで（なくてもよい）、リクエストの終わりちょうどまで読んでいるとき。
  それ以外（不正、時間切れ、知らない `Connection` の値、後ろに余分な byte が届いている）は閉じる。リクエストの境目を見誤ることがない。
- 1 本の接続で答えるのは 100 個まで。100 個目には `Connection: close` を付ける。
- **2 つ目からは、リクエストが 1 byte も届いていないうちは何も送らない**（`unasked`）。時間切れの 408 も送らず、黙って閉じる。
  送ると、client はそれを次のリクエストへの応答だと思ってしまう。
- **受け付けきれない接続が並んでいたら、遊んでいる接続を閉じて slot を譲る**（`Yields`）。
  32 本の keep-alive で、ほかの client を締め出すことはできない。リクエストの途中や応答の途中の接続は閉じない。

保証しないこと・しないと決めたこと:

- pipelining。まとめて 2 つ届いたら、1 つだけ答えて閉じる。残りは client が送り直す。
- 譲るまでの速さ。並んでいると分かれば、眠らずに次の周で譲る。譲れる接続がなければ、処理中のどれかが遊び始めてから譲る。
- 譲るのを最小限にすること。最後の slot が埋まったときは、まだ並んでいる接続があるかを `poll` で調べ、なければ誰も閉じない。
  約束したのは、**並んでいるかもしれないと知ってから、調べずに眠らないこと**まで（`is_unsure`）。必要がないのに閉じないことは、`try_keepalive.sh` で動かして確かめる。
- 譲るために閉じた接続の client が、失敗を見ないこと。閉じるのと同時に次のリクエストを送っていれば、応答は返らない。33 本以上つなぐと起きる。

### 正常な終了

SIGTERM か SIGINT（Ctrl+C）を受け取ると、待ち受けをやめ（`shutdown`）、遊んでいる接続はすぐに閉じ、
処理中の接続は終わりしだい閉じる。全部閉じたら、終了コード 0 で終わる。約束は `servers/epoll/specs/Server.antt` の `Wakes`・`IsDraining`・`Exits`。

保証すること:

- **signal の知らせがあったら、次にするのは待ち受けをやめることだけ。なければ、決してやめない**（`Wakes`、`exits_when_asked`）。
- やめたあとは、1 本も受け付けない（`Admits`）。眠ってよいのは、処理中の接続が残っていて、遊んでいる接続が 1 本もないときだけ（`IsDraining`）。
- 0 で終わるのは、開いている接続を全部閉じたあとだけ。接続も file も、閉じ残しはない（`leaves_nothing`）。準備に失敗したら 1。

保証しないこと:

- いつか終わること。1 つずつの段階に 10 秒の時間切れがあるので、受信と送信で長くても 20 秒余りだが、これは時計が進むことを前提にした話で、証明はしていない。
- 並んでいただけで、まだ受け付けていなかった接続に応じること。kernel が断る（client には RST が見える）。
- 2 回目の signal ですぐ止まること。無視する。すぐ止めたいときは SIGKILL を送る。
- 準備が済む前に届いた signal。既定の動作どおり、すぐに終わる。

`std::signal::Signals` は file descriptor の番号を契約で約束していない。どの番号を epoll に登録したかを証明するため、
signal を block するのだけを任せて、読むための signalfd は自分で開いている（「標準ライブラリの部品と、証明できる性質」の 2 の例）。

### アクセスログ

応答を 1 つ送り終えるたびに、stdout へ 1 行書く。形は `status リクエストの 1 行目`（例: `200 GET /style.css HTTP/1.1`）。
約束は `parts/connection/specs/Waiting.antt` の `noted`・`IsWhole` と、`parts/journal/specs/Lib.antt` の `line`。

保証すること:

- **最後まで書けた応答には、ちょうど 1 行。最後まで書けなかった応答には、何も残さない。**
- 行の中身は、実際に読んだリクエストと、実際に書いた応答から決まる。
- **リクエストに何が書いてあっても、1 回に書くのはちょうど 1 行**（`parts/journal/proofs/Meaning.antt` の `one_line`）。
  表示できる ASCII 以外は `?` にするので、偽の行を作ることも、端末を操作する文字を混ぜることもできない。
- 書くのは 1 行目だけで、200 文字まで。ヘッダー（Cookie など）と本文は残らない。query は残る。

保証しないこと:

- ログが実際に残ること。`write` の結果は見ない。disk が一杯なら、その行は失われ、応答はそのまま続く。
- **ログの読み手が遅いときに、止まらないこと。** stdout が pipe で、読み手が止まって一杯になると、`write` が待たされ、server 全体が止まる。
- 応答が client に届いたこと。kernel に渡し終えたことしか分からない。
- 時刻、client のアドレス、かかった時間。今は書いていない。

### 壊した版

「拒否された」だけでは、壊した箇所が見つかったことにはならない。コードの形が変わり、証明に書いた名前が消えただけでも拒否されるからである。
そこで、分岐や変数の形を残したまま意味だけを壊している。`../check.sh` は、名前が消えただけの拒否と、壊した関数とは別の所での拒否を、失敗として知らせる
（`../tools/refusal_place.py`）。壊した関数の中で、狙った誤りが理由になっているかまでは機械では分からないので、足したときに `broken/results.md` で見る。

`broken/answers_*`（28 件）、`broken/clock_*`（3 件）、`broken/connection_*`（27 件）、`broken/journal_*`（5 件）、`broken/epoll_*`（9 件）は、わざと壊した版で、どれも拒否される。
何を壊したかは `make_broken.py` に、拒否された理由は `broken/results.md` にある。
`epoll` は、約束の側を `servers/epoll/proofs/Meaning.antt` の補題が試すので、関数ごとの代表だけを残した。

- 途中経過: 前の接続の長さを引き継ぐ、page 全体を送る、先頭から送り直す
- 待ちと終わりの取り違え: EAGAIN で閉じる、切断なのに待つ、応答を用意しただけで一度も書かずに待つ
- 時計: 計り直さない、時間切れを見ない
- keep-alive: 閉じると伝えて続ける、100 個で止めない、遊んでいる接続に 408 を送る、譲らない、忙しい接続に譲らせる
- slot: 閉じずに空ける、最初の slot を見落とす
- epoll: 登録できなかった接続と会話する、知らせを読み違える、並んでいるかどうかを取り違える、空いた slot があるのに眠る、譲らせない
- 終わり方: SIGTERM を読まない、頼まれていないのに終わる、接続を閉じ残して終わる
- ログ: 1 文字しか書かない、2 行書く、client へ送る、送信の途中で切れたものを残す、改行や ESC をそのまま書く、ヘッダーまで書く

## `servers/web_file/`: 接続も file も、std の型の履歴で証明する

127.0.0.1:18085 で待ち受け、1 スレッドで 32 本までの接続を並行して処理する（keep-alive あり、受信と送信の timeout はリクエストごとに 10 秒ずつ）。
手で動かすときは、`public/` と `keys`（token の表。下の「note の API」）のある場所で `../bazel-bin/httpd/servers/web_file/web_file`。

`epoll/` は、接続を file descriptor の番号で持ち、「どの接続で何を呼んだか」を自分の記録の言葉で書いている。
`web_file/` は、fork した Rattle の `std::net::logged::accept` が返す `Connection` を使う。中に `File` を持つ別の型で、その接続への呼び出しだけの履歴（session）を持つので、
約束は「この session の履歴は、こういう呼び出しの並びである」と書ける。file の `File` も同じ言葉で書けるが、型は別なので、接続と取り違えると型 error になる。
file は `O_NOFOLLOW` を付けて開くので、fork で公開した `open_with` を使う（公式の std では、`custom_flags` に契約がなく、付けた flag を証明できない）。

接続 1 本の会話は、`converse` という 1 つの `async fn` である。socket がまだ読めない・書けない（EAGAIN）ときは `Pause` を await して、ほかの接続に譲る。
受け付けと epoll は [`../runtime/parts/listening`](../runtime/README.md)、会話を進めるところは `../runtime/parts/tasks` に任せる。`main` は、`listening.next(..)` が返した接続の会話を `tasks` に入れるだけである。
`listening` は、`web_file` の規則（`Serving`）が許す system call しか行わない。許すことは `web_file` の側で証明する（`proofs/Lib.antt` の `may_keep_listening`）。

時間切れに気づくのも会話である。受信と送信の始めに `Connection::now()` で時計を読み、read・write の直前に毎回読み直す。
この時計の読み取りは接続の session の履歴に入るので（fork で足した）、「直前に読んだ時刻で時間内だった」を、read や write と同じ形で証明できる。
`listening` は、知らせのない会話も 1 秒ごとに `poll` して、時計を読み直す機会を作る。

file を開くところも会話の中にある。`async fn` には `ensures io` のような全体の記録についての約束を書けないので、
`main` が接続ごとに `file_session()` で file 用の session を始めておき、会話の中で `session.open_with(..)` を呼ぶ。
1 つの session で開けるのは 1 回なので、リクエストの上限と同じ 100 個を `Vec` で渡し、リクエストごとに 1 つ使う。大きさのない型なので、メモリも system call も増えない。
こうすると、開いた結果が「この session の履歴」という普通の約束で返り、接続の read・write と同じ形で証明できる。
file の読み取りは epoll で待てないので、読んでいる間はほかの接続も止まる（上限は `largest` bytes）。

一番言いたいことは 5 つの law で、[`docs/web-file-guarantees.md`](../docs/web-file-guarantees.md) にある。規則は `servers/web_file/specs/Rules.antt`。結論は `Serving`（どの時点でも、全体の呼び出しが `IsNext` の並びになっている）。

保証すること:

- 呼び出しは、準備（token の表の読み取り・signal の block・socket・bind・listen・epoll・signalfd）と、accept・接続からの read・file の open と read・接続への write・close、待ち受ける socket の `shutdown` だけ。bind する address は固定。
- 接続から読むのは、リクエストがそろう前（`is_ready` が false）で、4096 byte に届く前だけ（`MayHear`）。
- 開く file は、始めに 1 回だけ開く `keys` のほかは、**ある接続の、そろったリクエストが指している名前**の `public/` + 名前だけ（`Wants`）。読み取り専用、`O_NOFOLLOW` 付き。
- 接続に書くのは、その接続から読んだ入力に対する正しい応答の続きだけ（`MaySay`）。**そろっていないリクエストに返せるのは 408 だけ**なので、途中まで届いた token や名前に応答することはない。file の応答なら、その中身は
  この process がその名前を開いて読み終え、閉じた結果である（`Fetched`。読めなくなった file や上限に届いた file を、全体として返さない）。
- **次のリクエストを読み始めるのは、前の応答を全部送り終えたあとだけ**（`Between`）。前のリクエストの byte は、次の応答に混ざらない。
- **アクセスログに書くのは、ある接続で最後まで送り終えた応答の 1 行だけ**（`MayLog`）。途中で切れた応答の行は書かない。受け付けた接続に、ログを書くこともない（`IsApart`）。
  行の形は `epoll` 版と同じで、偽の行や端末の制御文字を入れられない（`parts/journal/` の `one_line`）。
- 1 つのリクエストへの応答は、書き始める前に決まっていて、途中で変わらない（`Saying` の `response`）。
- 書き込み側を閉じることと、応答のあとに読み捨てることは、応答を全部送り終えたあとだけ（`IsOver`）。
- **file の応答の印（`ETag`）は、中身と同じ descriptor への fstat の答えで決まり（`tag_for`）、必ず中身より先に調べる**（`Loading`）。
  後から調べると、読んだあとに変わった file の印を、古い中身に付けてしまう。304 と 412 を返すときも、印は同じように調べたものである。
- 正しい応答に足すのは、`Date` と `Last-Modified` の行だけ（`Says`）。どんな日付を書くかは言わない。時計は、リクエストを受け終えたすぐあとに、この接続で読む（fork した std の `Connection::system_now()`）。
- 印を付けるのは、普通の file で、上限より小さいものだけ（`CanSend`）。directory と FIFO は 404、大きすぎる file は 500 で、どれも読まずに決め、条件が付いていても 304 にしない。
- **`Range` で頼まれたら、読んだ中身のその範囲だけを 206 で返す**（`sent`）。範囲が file の外なら 416。`If-Range` があれば、いまの印と完全に同じときだけ応じる。
  違うのに続きだけを送ると、client の手元で古い前半と新しい後半がつながってしまう。HEAD と空の file では範囲を見ない。
- file 以外の応答は `parts/answers/` の `respond` で、epoll 版と同じ。file の応答は、印・`Accept-Ranges`・`Cache-Control: no-cache`（保存してよいが、使う前に毎回確かめる）が epoll 版と違う。
- **どんなリクエストが来ても、panic で落ちない。** crate の全体に `#![never_panics]` を付けてある。会話は、まだ終わっていない間だけ `poll` する
  （`../runtime/parts/tasks` の `AllGoing`。終わった `async fn` をもう一度 `poll` すると panic する）。メモリ不足と stack の使いすぎは含まない。

保証しないこと:

- **次の 7 つ。** 動かす試験で確かめる。以前は証明もしていたが、破れても情報は漏れないので外した。外すときに試した間違いは [`docs/web-file-guarantees.md`](../docs/web-file-guarantees.md) にある。
  - 終わり方（`try_stop.sh`）: SIGTERM か SIGINT を受けたら、もう受け付けず、開いている接続を全部閉じてから 0 で終わる。
    epoll への登録に失敗した接続を閉じることは、試験でも起こせないので、読んで確かめただけである。
  - ログの行の数と順（`try_log.sh`）: 応答を 1 つ送り終えるたびに、ちょうど 1 行を、送った順に書く。
  - 読み捨て（`try_web_file.sh`）: 「閉じる」と伝えた応答のあと、残りを読み捨ててから閉じる（lingering close）。断られた client が、RST で応答を失わずに済む。2 秒か 8 MiB に達したらやめる。
  - 時間切れ（`try_web_file.sh`・`try_slow_client.sh`）: 受信は 10 秒で打ち切って 408 を返す。1 byte も届いていなければ、何も送らずに閉じる（1 つ目のリクエストでも同じ。epoll 版は 1 つ目なら 408 を返す）。
    送信も始めから計り直し、10 秒で打ち切る。時計が読めなければ、読み書きせずに閉じる。
  - 続け方（`try_keepalive.sh`）: 「続ける」と伝えるのは、ちょうど 1 リクエスト分だけ届いていて、`Connection` の値が妨げず、まだ 99 個目までのときだけ。1 本の接続で答えるのは 100 個まで。
  - 日付（`try_web_file.sh`。note の応答は `try_notes.sh`）: どの応答にも `Date` を付ける。時計が読めないか、日付に書けない時刻なら付けない。
    中身を返す応答（200・206・416）には、`Last-Modified` も付ける。`Date` より後なら、`Date` と同じ時刻にする。1970 年より前か 10000 年以降なら付けない。
  - 条件（`try_web_file.sh`）: 判定の順は、`If-Match` か `If-Unmodified-Since`（412）、`If-None-Match` か `If-Modified-Since`（304）、`If-Range` と `Range`（206・416）。
    印の条件があれば、日付の条件は見ない。読めない日付と、2 つ以上ある日付は無視する。304 と 412 では、中身を読まない。
- 受け付けたばかりで、まだ 1 byte も届いていない接続をすぐに閉じること。終わるように頼まれていても、時間切れ（10 秒）まで待つ。
- 10 秒ちょうどに閉じること。会話が時計を読み直すのは `poll` されたときなので、2 秒ほど遅れうる。`listening` が必ず `poll` することも、約束に入っていない。
- 何も送らない接続が 32 本あれば、ほかはそれが時間切れになるまで待たされる。
- 知らせのあった会話を必ず進めること、並んでいる接続を忘れないこと、`epoll_wait` で眠るのが全部の会話が待ちのときだけであることは、約束に入っていない（動作は `try_web_file.sh` で確かめる）。
- symlink をたどらないのは、最後の名前だけ。`public` という directory 自体が symlink なら、その先をたどる（`openat2` の `RESOLVE_BENEATH` を使っていない）。
- **印が同じなら中身も同じこと。** 印は大きさとナノ秒の更新時刻で決まる。大きさも更新時刻も変えずに中身を変えれば、304 で古いものが見え続ける。
  Linux 6.13 以降の ext4・tmpfs などでは、fstat で見られたあとの書き換えに必ず新しい時刻が付く（[multigrain timestamps](https://docs.kernel.org/filesystems/multigrain-ts.html)）ので、
  ふつうに書き換えて同じ印になることはない。起きうるのは、`touch -d` などで時刻を元に戻したときと、時刻の粗い filesystem や古い kernel のとき。nginx（秒と大きさ）と同じく割り切り、再確認はしない。
- **更新時刻の秒が同じなら中身も同じこと。** 日付は秒までなので、同じ 1 秒の中で 2 回書き換えると、`If-Modified-Since` だけを送る client には古いものが見え続ける。
  `ETag` も送る client（ふつうの browser）では、印が優先なので起きない。
- 更新時刻が未来の file に、日付の条件で 304 を返すこと。伝えた日付（`Date` と同じ）より更新時刻が後なので、毎回送り直す。
  同じ理由で、変わっていなくても、伝えた日付を `If-Unmodified-Since` で送り返されると 412 になる。
  伝える日付はリクエストのたびにいまの時刻になるので、伝えた日付のほうと比べても、1 秒経てば同じく 412 になる。
- `If-Range` に日付が書いてあるとき、範囲で答えること。いつも全体を返す。
- `Date` が正しい時刻であること。host の時計の答えをそのまま書く。
- **読んでいる途中で書き換えられた file の中身が、印と合っていること。** fstat で印を決めたあと、読む前に上書きされると、古い印に新しい中身が付く。
  `If-Range` や `If-Match` が合っていても防げず、206 では client の手元で新旧がつながったまま残りうる。読み終えてからもう一度 fstat すれば見つけられるが、していない。
  **file を更新するときは、別の名前で書いてから `rename` で置き換える。** 開いた file の中身は変わらないので、これは起きない。
- 範囲を頼まれたとき、必要な所だけを読むこと。file は全部読む（上限は 64 KiB）。
- 応答に使う file の中身は「この process が開いて読んだもの」で、「この接続のために読んだもの」とまでは結び付けていない。
- 読み捨てを必ず行うこと。ちょうど 1 リクエスト分だけ届いていて `Connection` も続ける形だったときは省く。
  8 MiB か 2 秒を超えて送り続ける client には、これまでどおり RST が届きうる。
- 読み捨てている間の slot。2 秒と少しの間は 1 本を占有し、混んでいても譲らない。
- **「閉じる」と伝えた最後の応答の行を、必ず書くこと。** 書かずに閉じても、契約には反しない。`try_log.sh` で動かして確かめる。
- ログが実際に残ることと、ログの読み手が遅いときに止まらないこと。どちらも `epoll` 版と同じ。
- slot を譲ること。空きがないのに接続が並んでいたら、次のリクエストを待つだけの接続を 1 本閉じる。
  最後の slot が埋まったときは、待ち受ける socket を epoll に登録し直し（`epoll_ctl_mod`）、並んでいると知らせがあったときだけ閉じる。どちらも `try_keepalive.sh web_file` で確かめる。

約束が意図したことを言えているかは、`proofs/Meaning.antt` の補題が確かめる。「そろっていないリクエストには 408 しか返せない」
「開いた file は必ず閉じる」のように、約束から言えるはずのことを書いてある。コードには触れないので、正しい版の検査の中で数秒で済み、CI でも毎回確かめられる。
補題に漏れがないかは `../tools/weaken_specs.py web_file` が見る。`specs/Rules.antt` の規則と定義の条件を 1 つずつ外し、どの補題も落ちなければ、その条件を表示する。

条件を外すだけでは、**値の誤り**は見つからない。約束とコードが同じように間違っていれば、証明はそのまま通ってしまう。
そこで同じ道具が、数を 1 増やす、`<` と `≤` や `true` と `false` を取り替える、`cond` の 2 つの枝を入れ替える、
、文字列の最後の 1 文字を変える、の 5 通りも 1 か所ずつ試す。最初に動かしたとき、条件を外す試験ではすべて気付いていたのに、`web_file` で 50 個、`epoll` で 13 個に気付かなかった。
「上限より小さい file に 500 を返す」「HEAD の 500 に本文を付ける」なども含まれていた。約束そのものは正しかったので、コードは変えず、補題だけを足した。
今は `answers`・`clock`・`files` と `runtime` の `web` も同じ道具で見ている。

- Linux に渡す番号（`socket` の引数など）は試さない。補題にしても同じ数を書き写すだけになる。動かす試験で見るが、`SOCK_CLOEXEC` のように動きに現れにくいものは残る。
- 待ち受けるアドレスだけは、std の `address_bytes` と突き合わせる（`only_from_here`）。
- 補題が気付いても、その値が望ましい値かどうかまでは分からない。10 秒や 64 KiB は、決めた値と同じだと言っているだけである。

補題は約束だけを試すので、**約束が実際のコードに付いているか**は分からない。それは、わざと壊した版 `broken/web_file_*`（29 件）で見る。

### note の API

`/notes` と `/notes/番号` への頼みには、`parts/notes` の表で答える。token と表は、全部の接続が共有する。読むのは `specs/Rules.antt` の `IsNoteAnswer` と、
`proofs/Privacy.antt` の文。

- **本人への応答は、本人が追加した note だけから決まる**（`only_mine`）。ほかの人の note は、応答の byte 列に何の影響も与えない。
  「追加した」とは、本人の token か、本人が login して受け取った cookie で名乗るリクエストが、ある接続に最後まで届いて、その中身の追加を頼んでいること（`AddedBy`）。
- **本人が決まらなければ、応答は note によらず同じ 401**（`nothing_to_strangers`）。
- note の場所への応答はこれだけで、`public/notes` という file があっても返さない（`only_note_answers`）。

表がいつ誰に書き換えられたかは追わない。代わりに、表の型が「どの note にも出どころがある」という、実行時には残らない条件を持つ（[`docs/shared-state.md`](../docs/shared-state.md)）。
一度成り立てば変わらない事実なので、ほかの接続が表を書き換えても壊れない。表を取り出して戻すまでの間に待ちはない。

note について述べないこと:

- **答えに使った表が、いまの表であること。** 自分の note をなくす実装でも、古い表で答える実装でも、契約には反しない。ほかの人の note が混ざらないことには影響しない。
  追加した note が見えることは、`try_notes.sh` で動かして確かめる。
- 保存。表はメモリの中だけにあり、終わると消える。

**token の表は、起動した場所の `keys` という file から読む。** 1 行に `番号 token` で、最後の行も改行で終える。64 KiB 未満。note を使わないなら、空の file を置く。

```bash
(umask 077; printf '1 %s\n' "$(openssl rand -hex 32)" > keys)
```

- file がない、読めない、symlink である、正しくない、のどれかなら、待ち受けを始めずに 1 で終わる（`try_keys.sh`）。理由は表示しない。
- `public/` の外にあるので、client に返すことはない。ほかの利用者が読めないようにするのは、置く人の役目である（権限は確かめない）。
- **表は、この process が最初に開いた file に書いてあった、ちょうど全部**（`AreKeys`）。開くのは 1 回だけで、**動いている間ずっと同じ表である**（`one_table`）。token を替えるには、起動し直す。

### login と session

`POST /session` に token を送ると session の値を cookie で受け取り、そのあとは cookie だけで note を読み書きできる。頼み方の表は `parts/logins` の節にある。
手前に HTTPS の proxy がある前提で、`web_file` は平文の HTTP だけを話す。

証明したこと（`proofs/Privacy.antt`）:

- **cookie の本人は、login した人**（`is_from`・`LoggedInWith`）。ある値で名乗った人を `u` とみなすのは、`u` の token での login に、その値を最後まで送り終えているときだけ。
  表にある token で名乗った人が、cookie で別の人になることもない（`token_decides`）。
- **session の値を渡すのは、token で名乗った login の応答だけ**（`only_login_gives`）。ほかの応答は、note か、決まったページか、file で、乱数と関係なく決まる。**ログの行は、渡した値によらない**（`log_hides`）。
- **本人が決まらなければ、いつも同じ 401**（`nothing_to_strangers`）。
- **別の site が送らせた cookie では追加できない**（`AddedBy` の `IsOwnPage`）。cookie で追加された note には、どれも `Sec-Fetch-Site: same-origin` の付いたリクエストがある。

値は、リクエストごとに kernel の `/dev/random` から 1 回で読んだ 32 byte で、足りなければ使わずに 503 を返す（`IsDrawing`）。session を始めるのは、応答を全部送り終えてからである。
途中で切れた応答の値は、使えるようにならない。送り終えてから表に入れるまでに待ちはないので、client が次を送ってきたときには、もう表にある。

証明していないこと（上の 4 つは動作試験 `try_session.sh` で確かめる。最後の 1 つは、試していない）:

- **logout が実際に表から消すこと。** 表の部品については証明した（`parts/sessions`）が、server がそれを呼ぶことは、契約に書けていない。共有する表の途中の変化を、別の会話に伝えられないため（[`docs/shared-state.md`](../docs/shared-state.md)）。
- **2 つの login に、同じ値を渡さないこと。** 読んだ byte を覚えておいて使い回す実装でも、契約には反しない。
- 正しい session を断らないこと。8 個までの制限。
- 401 の応答が、終わった session と知らない値で変わらないこと（note の場所では証明した。logout の応答では試験だけ）。
- 値が推測できないこと（kernel の乱数を信じる）、値の比較にかかる時間、盗まれた cookie、期限。session に期限はなく、logout するか、server が終わるまで続く。

**何手かの列で決まる動き**は、`try_histories.py` が試す。操作の列を 300 本作り、利用者が頼る規則だけを書いた小さな model と応答を比べる（約 3 秒）。
リクエストを途中まで送って止め、ほかの接続の操作をはさむ列も入る。食い違えば、操作を減らした短い列を表示する。

どこまで気付くかは、証明を通ってしまう壊した server で確かめた（2027-01-02）。8 つ作り、2 つは証明が拒否し、残る 6 つの全部に気付いた: logout が表に触れない、logout で全員の session が終わる、
login でほかの全員の session が終わる、session が 1 回しか使えない、値が e か f で始まる session だけ logout が効かない、上限に届くといつも利用者 1 の session が終わる。`try_session.sh` は、5 つ目に気付かなかった。

note と `/session` のほかのページと file は、これまでどおり token なしで返す。1 つの note は 2048 byte まで。受け取れるのは、ヘッダーも含めて 4096 byte までである。
