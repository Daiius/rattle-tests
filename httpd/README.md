# 性質を証明した小さな HTTP サーバー（実験）

`servers/` の crate だけが実行ファイルになる。`parts/` は、それが使うライブラリで、単独では動かない。

### 実行ファイル（`servers/`）

作った順に並べてある。**いま読むなら `epoll/`。**

| フォルダー | 待ち受け | 接続の扱い |
|---|---|---|
| `server/` | systemd に任せる（`try.sh` では 18080） | 標準入力から 1 リクエストを読み、標準出力へ応答して終わる。下の部品は使わず、単独で完結している |
| `no_heap_parts/` | `server/` と同じ | `server/` の判定部分に、ヒープ禁止の制限を付けた版 |
| `listener/` | 127.0.0.1:18081 | 1 本ずつ順番に処理し、応答のたびに閉じる |
| `epoll/` | 127.0.0.1:18082 | 1 スレッドで 32 本まで並行して処理する。keep-alive、アクセスログ、正常な終了がある |
| `web_file/` | 127.0.0.1:18085 | 1 スレッドで 32 本まで並行して処理する試作。1 接続 1 リクエスト。接続 1 本の会話を `async fn` で書く。接続は std の `Connection`、file は `File` として扱う。**fork した Rattle の std が要る**（下の節） |

### ライブラリ（`parts/`）

| フォルダー | 役目 |
|---|---|
| `request/` | リクエストの読み取り |
| `files/` | file を 1 つ読んで応答を作る |
| `answers/` | 読み取った結果から、どの応答を返すかを決める。system call は使わない |
| `clock/` | 時計の読み方と、時間切れの決め方 |
| `talk/` | **接続 1 本の会話の約束**（実行するコードはない）。`listener/` も `epoll/` も、これを満たす |
| `journal/` | アクセスログの 1 行を組み立てる |
| `connection/` | `epoll/` が使う、接続 1 本の状態機械。keep-alive とアクセスログもここ |

依存の向き（矢印の先を使う。ほかの部品を通して届くものは省いた）:

```
servers/listener ───────────────────┐
                                    ├→ talk ─→ answers ─→ files ─→ request
servers/epoll ─→ connection ────────┘    └───→ clock
                     └────→ journal ─→ request
servers/web_file ─→ answers ─→ files ─→ request
```

`../runtime/` からは、`servers/web` が `answers`・`files`・`request` を、`parts/server` が `clock` を使う。

### そのほか

- `examples/` リクエストの例の一覧と、文法・parser・別の実装との突き合わせ（下の節）
- `broken/` わざと壊した版。`../check.sh httpd` が、すべて拒否されることも確かめる
- `public/` 配信する file の見本
- `../check.sh httpd` 証明を検査してビルド（失敗すれば実行ファイルはできない）
- `./try*.sh` ビルドしたものを動かして確かめる。`try.sh`（server）、`try_listener.sh`（listener）、`try_listener.sh epoll`（epoll 版で同じ 109 項目）、
  `try_slow_client.sh`（listener の送信 timeout）、`try_epoll.sh`（並行動作）、`try_keepalive.sh`（keep-alive）、
  `try_stop.sh`（正常な終了）、`try_log.sh`（アクセスログ）、`try_web_file.sh`（`web_file` の並行動作と timeout）。どれも 1 分以内に終わり、並べて実行できる

`server/` が何を保証するかは `servers/server/specs/Lib.antt` にある。ほかは、下のそれぞれの節に書く。
`server/` の保証に含まれないもの: 遅い接続や大量接続、TLS、処理時間、ランタイム自身のシステムコール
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
`servers/listener/` が使う。**約束を知るには `parts/request/specs/Grammar.antt` を読む。** 結論は一番下の `Request` にある。
言葉の定義は、ヘッダーの形が `Headers.antt`、`Host` と `Content-Length` の値が `Fields.antt`。

保証すること:

- 読み取れたなら、入力は文法どおりの形をしている。読み取れないなら、どう区切ってもその形ではない。
- 区切り方は、ヘッダー、本文の始まり、全体の長さも含めて 1 通りしかない（`parts/request/lemmas/Meaning.antt` の `only_one`）。
- 後ろに何が続いても読み方は変わらない（同じファイルの `longer`）。本文が少しずつ届いても、答えは同じ。
- どんな入力でもパニックせずに終わる。システムコールは呼ばない。

文法の決まり:

- 1 行目: メソッドは英大文字と `-`、request target は `/` で始まる目に見える ASCII 文字、version は `HTTP/1.1` だけ。
- ヘッダー: `名前:値` と CRLF。名前は RFC 9110 の token、値はタブ以外の制御文字を含まない。
- `Host` はちょうど 1 つ。名前の大文字と小文字は区別しない。最後に空行が要る。
- `Host` の値は空でなく、ホスト名・IP アドレス・ポートに使う文字だけでできている。
- `Content-Length` は 0 個か 1 個。値は数字だけで、10^15 以下。なければ本文の長さは 0。
- `Transfer-Encoding` があれば断る。本文の終わりの決め方が 2 通りになるのを避けるため。

保証しないこと・しないと決めたこと:

- **`Host` の値は文字を見るだけ。** `a:b:c` や `[[` のような、並びがおかしいものは通る。自分宛てかどうかも見ない。
- **本文が届いているかは見ない。** 返すのは宣言された長さで、届いたかどうかは使う側（`servers/listener/`）が確かめる。
- 同じ値の `Content-Length` が 2 つある場合も断る。RFC では 1 つにまとめてもよいとされている。
- `%2F` などの復号や、`..` の整理はしない。request target は受け取ったバイト列のまま（復号は `parts/answers/` がする）。
- `HTTP/1.0`、`http://` で始まる request target、`OPTIONS *` は断る（400）。小文字などを含むメソッドも、RFC では許されるが断る。

`broken/request_*` は、読み取りをわざと壊した 22 件。甘すぎるものだけでなく、厳しすぎるものも拒否される。
`parts/request/`・`parts/answers/`・`parts/files/`・`parts/clock/`・`servers/listener/`・`parts/connection/`・`parts/journal/`・`servers/epoll/`・`servers/web_file/` を変えたら `./make_broken.py` で作り直す。
忘れると、壊した箇所と関係のない理由で拒否されてしまうので、`check.sh` は、古いままなら検査せずに止まる。

## `examples/`: 文法そのものの書き間違いを探す

「parser は文法のとおり」は証明してあるが、**文法を書き間違えていても、その証明は通る**。そこで、証明の外から確かめる。

`examples/requests.txt` に、リクエストの例 90 件と正しい答えを書いた。答えは、コードの動きからではなく RFC から書く。
RFC では許されるか、受け取る側に任されているが、ここでは断るものは `strict` として区別する。この一覧を 3 通りに使う。

| 確かめること | 方法 |
|---|---|
| 文法（`Request`）が、一覧の答えのとおりに読む・断る | `examples/make.py` が一覧から `proofs/Requests.antt` を作り、AnTT が計算する。`../check.sh httpd` で検査される |
| 動かした parser が、一覧の答えのとおりに答える | `examples/try.py` |
| 別の HTTP parser（Node.js の `llhttp`）と、同じ読み方をする | `examples/try.py`。一覧の例を 1 byte ずつ変えたものと、部品から組み立てたもの、合わせて約 26 万件 |

```sh
tools/bazel.sh build //httpd/examples && httpd/examples/try.py   # Node.js が要る。数秒で終わる
```

結果（2026-12-24、llhttp 9.5.0、3 通りの seed）:

- 一覧は 90 件とも答えのとおりだった。文法の誤りは見つかっていない。
- **両方が受け付けて、method・request target・全体の長さのどれかが違ったものは 0 件**だった。
- 片方だけが受け付けたものは、すべて理由が分かっている（`Host` を調べる、`Transfer-Encoding` を断る、llhttp が知らないメソッドを通す、など）。
  種類は `try.py` の `why_stricter`・`why_looser` にあり、当てはまらない違いが 1 つでもあれば失敗する。
- parser をわざと壊した 8 種類は、どれも見つかった。`Host` が 2 つあるものを通す誤りは、llhttp も通すので、一覧だけが見つけた。

分からないこと:

- llhttp と同じ所を同じように間違えていて、一覧にもないもの。
- 前段に置く proxy が llhttp と違う読み方をする場合。比べた相手は 1 つだけである。

## `parts/files/`: file を 1 つ読んで応答を作る（ライブラリ）

`servers/listener/` が使う。`public/` の直下にある file を開き、全部読み、閉じて、応答を組み立てる。
**約束を知るには `parts/files/specs/Names.antt`（どの名前を許すか）と `Fetch.antt`（開いてから閉じるまで）を読む。**

保証すること:

- 開く path は `public/` + 名前。名前は 100 byte 以下で、英数字と `-` `_` `.` と空白と、ASCII でない文字（128 以上の byte）だけ。先頭は `.` ではない。
  つまり `/` も `..` も NUL も入らない（`parts/files/proofs/Meaning.antt` の `stays_inside`）。
- 読み取り専用で開く。`openat2` に `RESOLVE_BENEATH` と `RESOLVE_NO_SYMLINKS` を必ず付ける。
- 開けた file は、読み取りに失敗したときも含めて、ちょうど 1 回閉じる。
- 200 の本文は、今そこで読んだ file の中身そのもの。途中で失敗したものや、65536 byte 以上のものを 200 では返さない。
- `Content-Length` は本文の長さと一致する（`reads_back` が、書いた 10 進を読むと元の数に戻ることを示す）。

保証しないこと・しないと決めたこと:

- **`public/` に何を置くか。** 置いた file は、名前の規則に合えば誰でも読める。hard link や bind mount で外の file を置いた場合も同じ。
- **symlink をたどらないことそのもの。** 証明したのは「たどるなという flag を必ず渡す」までで、守るのは Linux の仕事である。
- 読んでいる途中で file が書き換わったときの一貫性。前半が古く、後半が新しいことはありうる。
- 名前の分からない失敗の区別。権限がない、directory だった、読み取りに失敗した、はどれも 404 になり、記録も残らない。
- 名前が正しい UTF-8 かどうか。128 以上の byte は、並びを見ずに通す（Linux の file 名はただの byte 列なので、安全性には関わらない）。
- directory の階層、range、`ETag` などによる再検証はしない。

`broken/files_*` は、わざと壊した 12 件。

## `parts/answers/`: どの応答を返すか（ライブラリ）

届いた bytes から、返す応答を決める。約束は `parts/answers/specs/Pages.antt`。下から読むとよい。

| 関数 | 答えること |
|---|---|
| `is_ready` | 応答できるところまで届いたか |
| `respond` | file 以外の応答（`/`、`/health`、400、404、405、413、431 など） |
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

## `servers/listener/`: 自分で待ち受ける版

127.0.0.1:18081 で待ち受け、接続を 1 本ずつ処理し続ける（シングルスレッド、1 接続 1 リクエスト、`Connection: close`）。
systemd は要らない。`../check.sh httpd` でビルドし、`./try_listener.sh` で動かして確かめる（1 分以内）。
送信の timeout は `./try_slow_client.sh` で確かめる（送信 buffer を絞った専用の network namespace の中で動かす。20 秒ほど）。
手で動かすときは、この `httpd/` で `../bazel-bin/httpd/servers/listener/listener`。止めるには Ctrl+C。
配信するのは**起動した場所**の `public/` の中で、見本が `httpd/public/` にある（http://127.0.0.1:18081/hello.html）。

約束は次の順に読む。

1. `servers/listener/specs/Server.antt` 全体の約束。結論は `Serving`
2. `parts/talk/specs/Conversation.antt` 接続 1 本の会話の約束。結論は `Talk` と `IsOver`
3. `parts/answers/specs/Pages.antt` 入力と応答の対応。結論は `respond`（file 以外で何を返すか）、`wanted`（いつ file を探すか）、`file_response`（file の応答）、`is_ready`（どこまで読むか）
4. `servers/listener/specs/Calls.antt` システムコールの記録の言葉
5. `Steps.antt` 関数どうしの受け渡し。内部用なので、約束を知るだけなら読まなくてよい

保証すること（`Serving`。プログラムが動いている間、どの時点でも成り立つ）:

- システムコールは「準備」と、その後の「接続 1 回分」の並びだけ。途中のものは最後の 1 回分に限る。
- 1 回分で使うのは、accept が返した file descriptor と、その応答のために開いた file だけ。
  書いたものは、**その 1 回分の中で読んだ入力と file** から決まる応答の先頭部分である。
  file descriptor の数字は使い回されるが、数字ではなく accept から close までの区間で区別しているので、接続どうしは混ざらない。
- 次の accept の前に、前の接続も file も 1 回ずつ閉じている。開いたままなのは、接続と file の 2 つまで（`servers/listener/proofs/Meaning.antt`）。
- file system に触るのは、リクエストが全部そろい、正しい形で、GET か HEAD で、名前が規則に合うときだけ。時間切れのときは触らない。
  file があれば 200、なければ 404、大きすぎれば 500。`/` と `/health` は組み込みのページのままで、file では置き換えられない。
- 受信と送信に、1 回あたり 5 秒の timeout を付け終えるまで読まない。読むのは 4096 バイトまで。
- **受信全体の timeout は 10 秒。** 受信の始めと、read の前に毎回時計を読み、10 秒に達していたら read せずに 408 を返して閉じる。
  時計が読めなかったときも同じ。秒単位の時計なので、実際に打ち切るのは 9 秒を過ぎてから 10 秒までの間になる。
- **送信全体の timeout も 10 秒。** 送信の始めから計り直し、write の前に毎回時計を読む。10 秒に達していたら、write せずに閉じる。
- 書き始めるのは、リクエストがそろったか、断ると決まったか、上限まで読んだか、時間切れになったあと。本文は、宣言された長さだけ待つ。
- それまでに読んだもので足りていれば、もう読まない（`InTime`）。
- 閉じるのは、応答を全部書いたか、読み書きが進まなくなったか、送信が時間切れになったか、timeout を付けられなかったときだけ。
- 1 行目かヘッダーが正しくなければ 400、組み込みのページも file もなければ 404、組み込みのページへの GET と HEAD 以外なら 405。`?` 以降は無視する。
  本文まで含めて 4096 バイトを超えるなら、本文を待たずに 413。4096 バイト読んでも空行がなければ 431。
- HEAD への応答は、同じ request target への GET の応答から本文だけを除いたもの（組み込みのページは `parts/answers/proofs/Meaning.antt` の
  `head_like_get`、file は `parts/files/proofs/Meaning.antt` の `head_then_contents`）。
  GET 以外にページの中身を返すことはない。
- パニックしない。終わるのは準備に失敗したときだけで、終了コードは 1。

保証しないこと:

- HEAD に 400 か 431 を返すときに本文を省くこと。メソッドが分かる前に断るので、本文が付く。
- いつか応答すること。待っているだけ、という状態も約束に反しない。
- 実際の経過時間。証明できるのは「時計の値が 10 秒に達していたら、次の read をしない」ことまでで、時計が正しく進むことと、
  read が 5 秒で戻ることは Linux に任せている。その前提のもとで、受信は長くても約 15 秒（10 秒の直前に始めた read が 5 秒待つとき）。
- 送信も同じ前提で、長くても約 15 秒（10 秒の直前に始めた write が 5 秒待つとき）。
- 応答が client に届くこと。計っているのは kernel に渡し終えるまでの時間で、既定の設定では 64 KB がほぼ一度に送信 buffer へ入る。
  その後の配送は kernel が受け持つので、遅い client がいても次の client は待たない。
- 時間切れで打ち切ったことを client に伝えること。途中まで送ったあとなので、別の応答は返せない。client は `Content-Length` より短いことで気づく。
- 多数の遅い client への耐性。1 本ずつ処理するので、受信と送信で合わせて 20〜30 秒ずつ居座られれば、その間ほかの client は待つ。
- accept が失敗し続ける状況（OS 全体の fd 不足など）での CPU 使用量。すぐにやり直すので空回りする。
- 本文を使うこと。長さどおりに読むだけで、中身は捨てる（今のページはどれも本文を使わない）。
- 読みすぎないこと。最後の 1 回の読み取りで、宣言された長さより後ろ（次のリクエストなど）まで届くことはある。
  その分は捨てる（keep-alive のある `servers/epoll/` では、このとき必ず `Connection: close` を付けて閉じる）。
- `Expect: 100-continue` への対応。待つ client は、自分の時間切れまで本文を送ってこないことがある。
- 読み残しがあるまま閉じたときに、応答が相手に届くこと（上限を超えるリクエストなど。相手には RST が見えることがある）。
- Linux やランタイムの正しさ、TLS など。公開環境では使わない。

`SIGPIPE` はランタイムが起動時に無視するので、切断済みの相手へ書いても落ちない（`write` がエラーを返すだけ）。

`broken/listener_*`（13 件）、`broken/answers_*`（22 件）、`broken/clock_*`（3 件）は、わざと壊した版で、どれも拒否される。
接続の扱い（閉じない、2 回閉じる、別の file descriptor へ書く、前の接続への応答を返す、timeout が無効）、
読み方（早すぎる、本文を待たない、断るのに待つ、足りているのに読む）、
timeout（読んだ時計を使わない、100 秒待つ、読み書きのたびに計り直す、時計の失敗を見逃す、後戻りする時計で計る、408 を返さない）、
送信（先頭から送り直す、残りを送らずに閉じる）、
応答（メソッドを確かめない、`?` 以降を切り離さない、HEAD に本文を付ける、HEAD の空行まで削る、413 を出さない）、
`%` の復号（復号する前の path でページを選ぶ、崩れた `%` の手前までを使う、桁を間違える）、
file（名前を確かめない、POST にも返す、HEAD に中身を付ける、`/health` を隠す、途中までを 200 で返す、buffer 全体を返す）。
何を壊したかは `make_broken.py` に、拒否された理由は `broken/results.md` にある。

## `servers/epoll/`: 1 スレッドで並行して処理する版

127.0.0.1:18082 で待ち受け、32 本までの接続を並行して処理する。返す応答と、1 リクエスト分の会話の約束は `servers/listener/` と同じ。
手で動かすときは、この `httpd/` で `../bazel-bin/httpd/servers/epoll/epoll`。stdout にアクセスログが出る。止めるには Ctrl+C（処理中のものを終えてから止まる）。

仕組み:

1. 接続ごとの途中経過（読んだ byte 列、応答、どこまで書いたか、始めた時刻）を、32 個の slot に置く。
2. socket は O_NONBLOCK なので、`read` と `write` は待たずに EAGAIN を返す。`parts/connection/` の `drive` は、
   進められるだけ進めて、EAGAIN になったら途中経過を slot に残して戻る。
3. 全部の slot が待ちになったら `epoll_wait` で眠る。起こされたら、知らせのあった slot を進め、空いた slot で accept する。
4. 眠るのは長くても 1 秒。起きるたびに、知らせのない slot も時間切れかどうかだけは見る。

約束は `servers/epoll/specs/Server.antt`（結論は `Serving`）、`parts/connection/specs/Waiting.antt`（待ちと終わりの見分け方）、
`parts/talk/specs/Conversation.antt`（接続 1 本の会話）の順に読む。

保証すること（`Serving`。どの時点でも成り立つ）:

- **接続ごとに記録を抜き出してつなぐと、`servers/listener/` と同じ会話の約束を満たす。** 書いたものは、その接続で読んだ入力と、
  その接続のために読んだ file だけで決まる。ほかの接続のものは混ざらない。timeout も、4096 byte の上限も同じ。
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
- `servers/listener/` の「保証しないこと」のうち、1 本ずつ処理することから来るもの以外は、こちらにも当てはまる。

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
- 譲るまでの速さ。並んでいることに気づいた次の周で譲るので、その間に誰の知らせもなければ、1 秒ほど待つ。
- 譲るのを最小限にすること。最後の slot が埋まると、まだ並んでいる接続があるか確かめられないので、
  待つ client がいなくても、遊んでいる接続を先に手放すことがある。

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
そこで、分岐や変数の形を残したまま意味だけを壊し、理由が壊した箇所を指しているかを `broken/results.md` で確かめている。

`broken/connection_*`（25 件）、`broken/journal_*`（5 件）、`broken/epoll_*`（31 件）は、わざと壊した版で、どれも拒否される。

- 途中経過: 前の接続の長さを引き継ぐ、page 全体を送る、先頭から送り直す
- 待ちと終わりの取り違え: EAGAIN で閉じる、切断なのに待つ、応答を用意しただけで一度も書かずに待つ
- 時計: 計り直さない、時間切れを見ない
- keep-alive: 閉じると伝えて続ける、100 個で止めない、遊んでいる接続に 408 を送る、譲らない、忙しい接続に譲らせる
- slot: 閉じずに空ける、閉じても空けない、使用中の slot を上書きする、待ちの接続を閉じる
- epoll: 別の slot の目印で登録する、知らせを読み違える・読み落とす、並んでいる接続を忘れて眠る、止まる socket を受け付ける、100 秒眠る
- 終わり方: 頼まれても終わらない、頼まれていないのに終わる、処理中の接続を残して終わる、やめたあとも受け付ける
- ログ: 1 文字しか書かない、2 行書く、client へ送る、送信の途中で切れたものを残す、改行や ESC をそのまま書く、ヘッダーまで書く

## `servers/web_file/`: 接続も file も、std の型の履歴で証明する版（試作）

127.0.0.1:18085 で待ち受け、1 スレッドで 32 本までの接続を並行して処理する（1 接続 1 リクエスト、`Connection: close`、受信と送信の timeout は 10 秒ずつ）。
手で動かすときは、`public/` のある場所で `../bazel-bin/httpd/servers/web_file/web_file`。

ほかの版は、接続を file descriptor の番号で持ち、「どの接続で何を呼んだか」を自分の記録の言葉で書いていた。
この版は、fork した Rattle の `std::net::logged::accept` が返す `Connection` を使う。中に `File` を持つ別の型で、その接続への呼び出しだけの履歴（session）を持つので、
約束は「この session の履歴は、こういう呼び出しの並びである」と書ける。file の `File` も同じ言葉で書けるが、型は別なので、接続と取り違えると型 error になる。
file は `O_NOFOLLOW` を付けて開くので、fork で公開した `open_with` を使う（公式の std では、`custom_flags` に契約がなく、付けた flag を証明できない）。

接続 1 本の会話は、`converse` という 1 つの `async fn` である。socket がまだ読めない・書けない（EAGAIN）ときは `Pause` を await して、ほかの接続に譲る。
`main` は epoll の知らせを見て、該当する会話の `poll` を呼ぶだけで、約束を守る責任はすべて会話の側にある。

時間切れに気づくのも会話である。受信と送信の始めに `Connection::now()` で時計を読み、read・write の直前に毎回読み直す。
この時計の読み取りは接続の session の履歴に入るので（fork で足した）、「直前に読んだ時刻で時間内だった」を、read や write と同じ形で証明できる。
`main` は、知らせのない会話も 1 秒ごとに `poll` して、時計を読み直す機会を作る。

file を開くところも会話の中にある。`async fn` には `ensures io` のような全体の記録についての約束を書けないので、
`main` が接続ごとに `file_session()` で file 用の session を始めておき、会話の中で `session.open_with(..)` を呼ぶ。
こうすると、開いた結果が「この session の履歴」という普通の約束で返り、接続の read・write と同じ形で証明できる。
file の読み取りは epoll で待てないので、読んでいる間はほかの接続も止まる（上限は `largest` bytes）。

約束は `servers/web_file/specs/Rules.antt`。結論は `Serving`（どの時点でも、全体の呼び出しが `IsNext` の並びになっている）。

保証すること:

- 呼び出しは、準備（socket・bind・listen・epoll）と、accept・接続からの read・file の open と read・接続への write・close だけ。bind する address は固定。
- 接続から読むのは、リクエストがそろう前（`is_ready` が false）で、4096 byte に届く前だけ。EAGAIN 以外の error のあとや、相手が閉じたあとは、もう読まない。
- **受信全体の timeout は 10 秒。** どの read も、時計を読んだ直後で、受信の始めから 10 秒たっていないときだけ。10 秒に達していたら、読まずに 408 を返す。
  送信も始めから計り直し、write について同じことが成り立つ。10 秒に達していたら、書かずに閉じる。時計が読めなければ、読み書きせずに閉じる。
- 開く file は、**ある接続の、そろったリクエストが指している名前**の `public/` + 名前だけ（`Wants`）。読み取り専用、`O_NOFOLLOW` 付き。
- 接続に書くのは、時間切れなら 408、そうでなければその接続から読んだ入力に対する、ただ 1 つの正しい応答の続きだけ（`MaySay`）。file の応答なら、その中身は
  この process がその名前を開いて読み終え、閉じた結果である（`Fetched`。読めなくなった file や上限に届いた file を、全体として返さない）。
- 応答は `parts/answers/` の `respond` か `file_response` で、listener 版と同じ。

保証しないこと（listener 版との違い）:

- 10 秒ちょうどに閉じること。会話が時計を読み直すのは `poll` されたときなので、2 秒ほど遅れうる。`main` が必ず `poll` することも、約束に入っていない。
- 何も送らない接続が 32 本あれば、ほかはそれが時間切れになるまで待たされる。
- 知らせのあった会話を必ず進めること、並んでいる接続を忘れないことは、約束に入っていない（`try_web_file.sh` で動かして確かめる）。
- symlink をたどらないのは、最後の名前だけ。`public` という directory 自体が symlink なら、その先をたどる（`openat2` の `RESOLVE_BENEATH` を使っていない）。
- 応答に使う file の中身は「この process が開いて読んだもの」で、「この接続のために読んだもの」とまでは結び付けていない。
- 408 が必ず届くこと。まだ読んでいない byte が残ったまま閉じると、Linux は RST を返し、client が応答を読む前に捨てることがある（lingering close をしていない）。
- keep-alive はない（次に足す予定）。

`broken/web_file_*` は、わざと壊した 21 件。
