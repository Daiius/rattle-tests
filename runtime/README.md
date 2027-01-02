# 小さな非同期ランタイム

`servers/` の crate だけが実行ファイルになる。`parts/` は、それが使うライブラリで、単独では動かない。

| フォルダー | 種類 | 役目 |
|---|---|---|
| `servers/echo/` | 実行ファイル（127.0.0.1:18083） | 受け取ったものをそのまま返す |
| `servers/web/` | 実行ファイル（127.0.0.1:18084） | HTTP で応答する。**いま読むならこれ** |
| `parts/driver/` | ライブラリ | `async fn` から頼まれた system call を行う。接続 1 本分 |
| `parts/server/` | ライブラリ | 複数の接続を epoll で並行に進める。会話の中身は知らない |
| `parts/tasks/` | ライブラリ | どんな `async fn` でも 32 個まで持ち、並行に進める。通信は知らない。`../httpd/servers/web_file` が使う |
| `parts/listening/` | ライブラリ | 接続を受け付け、epoll の知らせに合わせて `tasks` を進める。接続で何を話すかは知らない。`../httpd/servers/web_file` が使う |
| `parts/pieces/` | ライブラリ | 中断をはさむ `async fn` の約束を確かめた試作。ほかからは使わない |

```
servers/echo ─┐
              ├→ parts/server ─→ parts/driver
              │       └──→ ../httpd/parts/clock（時計の読み方）
servers/web ──┘
     └→ ../httpd/parts の answers・files・request（どの応答を返すか）
```

## Rattle の async でできること（2026-12-20 に試作で確認。コミット 3237c1496）

言語と標準ライブラリに `async fn`・`.await`・`Future`・`Waker`・`Context` がある。実行器はない（例はどれも自分で `poll` を繰り返す）。

| したいこと | 結果 |
|---|---|
| `async fn` に `requires`・`ensures` を付ける | できる。途中で捨てたときの約束 `canceled` も書ける |
| `async fn` に `always io`・`ensures io` を付ける | **できない**（an `async fn` may have only plain clauses） |
| trait の method（`Future::poll` など）に IO の契約を付ける | **できない**（a trait's method only starred ones） |
| `async fn` の中で IO をする | `#[unconfined]` を付ければ呼べる。ただし、IO については何も約束できない。付けなければ「IO をしない」という約束になり、`io::write` は断られる。IO の契約がある関数は呼べない |
| `Rc<Cell<Option<u8>>>` を受け渡し口にして、届くまで `.await` で待つ | できる（dev の検査を通過） |

ほかに、契約を読んで分かったこと:

- `Waker::wake` の契約には「相手が行列に入る」といった約束がない。中身は `dyn Task` で、何をするか分からないため。
  std の `Waker` だけに頼ると、起こし忘れがないことは証明できない。
- `Future` の契約は、進んだ先の状態を `reaches` でつなぐ。どの順に進めても、終わったときの結果は `ensures` を満たすと言える。

## 中断をはさんでも「自分の分」は約束できる（`parts/pieces/`）

`always io`・`ensures io` は program 全体の記録についての約束なので、`async fn` には付けられない。
しかし、**file ごとの履歴を値として持つ型**を `&mut` で受け取れば、普通の `ensures` で「この file への呼び出しは、これだけ」と言える。
std の `fs::logged::Logged` がその形で、契約の `MayDo` は「ほかの file がその間に何をしていてもよい」前提で書かれている。

- `parts/pieces/`: `write` →（中断）→ `write` の `async fn` が、ちょうどこの 2 回だけだと証明した。
- `broken/pieces_writes_thrice/`: 3 回書く版。拒否される。
- 約束できるのは**終わったとき**の話。終わる前に捨てられたときは `canceled` に書く。いつか終わることは言えない。
- std で `Logged` を実装しているのは `File` だけで、socket 版は見つからない。同じ型を外の crate で作ることもできない
  （system call を宣言できるのは `core`・`alloc`・`os`・`std` だけ）。socket では次の `parts/driver/` の方法を使う。
  経緯は [`docs/library-contracts.md`](../docs/library-contracts.md)。

## 接続を std の型で持つなら、IO は会話の中で行える（`parts/tasks/`・`parts/listening/`）

fork した Rattle の `Connection` は履歴を値として持つので、`async fn` が自分で読み書きできる。下の節の `driver` のような受け渡しは要らない。
残るのは「どの会話を、いつ進めるか」だけで、それをこの 2 つに分けた。使う側はこう書く。

```rust
while let Some((number, connection)) = listening.next(&mut talks, &crowded) {
    talks.add(number, converse(connection, ..));
}
```

| 部品 | 保証すること |
|---|---|
| `tasks` | 持っているものは、どれもまだ終わっていない（`AllGoing`）。だから、進めても、途中で捨てても panic しない |
| `listening` | 行う system call は `specs/Lib.antt` の `Starts` と `Serves` に挙げたものだけ。返す接続は、いま受け付けたばかりのもの（`IsFresh`） |

`listening` を使う側は、自分の規則（`File` の `allows`）がそれらの system call をいつでも許すことを示す（`Permits`）。
会話を受け取る closure を渡す形にしなかったのは、closure の契約にその規則を書けないため。

**保証しないこと**: 知らせのあった会話を必ず進めること、並んでいる接続を忘れないこと、全部が待ちのときだけ眠ること、終わるように頼まれたら終わること。
`async fn` が待ちで止まったとき、何をしたかを呼ぶ側に伝えられないためである。`../httpd/try_web_file.sh`・`try_keepalive.sh`・`try_stop.sh` で確かめる。

## socket では、IO を実行器に任せる（`parts/driver/`・`parts/server/`・`servers/echo/`・`servers/web/`）

`async fn` は処理を頼むだけで、system call は普通の関数である実行器が行う。実行器には `ensures io` を付けられる。

```
async fn ── Stream ──[ Mailbox ]── Driver ── read / write（system call）
           頼む・受け取る        引き受ける・返す
```

| 置き場所 | 中身 |
|---|---|
| `parts/driver/src/lib.rt` | `Stream`（async 側の `read`・`write`）、`Driver`（実行器側）、`Mailbox`（容量 1 の受け渡し口）、`Rule`（接続の規則） |
| `parts/driver/specs/Passing.antt` | 要の `Linked`。両側の履歴のずれは、mailbox にある分だけ |
| `parts/driver/specs/Calls.antt` | 外に見せる約束 `Talks`。どの system call も、そのときの履歴で規則が許したもの |
| `parts/driver/specs/Files.antt` | file を開く・読む・閉じる処理と、それで履歴がどう変わるか |
| `parts/driver/src/share.rt` | 2 者が持ち合って必ず一致する ghost state。実行時には何も残らない |
| `parts/server/` | `serve(address, begin)`。1 スレッドで、32 本までの接続を epoll で並行に進める。会話の中身は知らない |
| `servers/echo/` | 受け取ったものをそのまま返す server（127.0.0.1:18083）。会話の `async fn` と規則だけ |
| `servers/web/` | HTTP の server（127.0.0.1:18084）。keep-alive に対応し、決まったページか、作業フォルダーの `public/` の中の file を返す。会話の `async fn` と規則だけ |

つなぎ方: `Stream` と `Driver` は、接続の履歴（頼んでいる処理、受け取った bytes、送った bytes、開いている file、読み終えた file、受け付けた時刻、最後に読み終えた時刻）をそれぞれ ghost state として持つ。
`Stream` の `read`・`write` には「規則（`Rule`）が今の履歴で許す処理であること」という `requires` がある。
そのため実行器は、`async fn` の中身を知らなくても「行う system call は、どれも規則どおり」と `always io` で約束できる。

### 並行に進める仕組み（`parts/server/src/lib.rt`）

- slot ごとに `Running { descriptor, driver, future }` を持つ。future は動かせないので `Pin<Box<F>>` で heap に置く。
- `advance`: `work`（system call を 1 回）→ `poll` → `take`（次の頼みごとを引き受ける）を繰り返す。
  EAGAIN なら頼みごとを引き受けたまま抜け、epoll の知らせが来たら同じ system call からやり直す。
- 1 つの番の読み書きは 64 回まで（`BUDGET`）。使い切ったら順番を譲り、譲った接続がある間は眠らない。tokio の coop budget と同じ考え方。

### timeout（待つ長さの上限）

`async fn` の中では、`stream.read(LIMIT).await` のように上限を渡すだけである。時間切れも返事の 1 つで、`Answer.is_late` で分かる。

- **数え始め**: その処理が最初に EAGAIN になった時刻。`Driver` が覚えていて、途中で空振りの知らせが来ても数え直さない。
- **計り方は 2 通り**（`Limit`）。`Each(10)` は読み書き 1 回ごとに計り直す（`echo`）。`Total(10)` は、読む処理が続く間（または書く処理が続く間）の全体で、少しずつ進んでも計り直さない。
  直前が `Each` の処理なら、`Total` はそれが終わった時刻から計り始める。`web` はこれを使い、リクエストを待つ時間（`Each`）と、受信の時間（`Total`）を分けている。
  計り始めを覚えておくのは実行器で、`async` 側は時計を持たない。
- **打ち切り**: `limit` を超えていたら、もう 1 回だけ system call を試し、それも EAGAIN なら打ち切る。届いたばかりの bytes を捨てない。
- **気付き方**: `serve` は 1 周に 1 回だけ時計を読む（nginx と同じ）。時間切れの slot には、epoll の知らせがなくても番を回す。
  眠るのは長くて 1 秒なので、黙っている接続だけでも、1 秒に 1 回は調べる。
- **時刻と記録**: 時計を読むのは接続の外なので、記録の system call 1 つずつに、その周の時刻の印を付けた（`Timed`）。
  「いつから待ち、いつ打ち切ったか」が、接続の記録だけで言える。

時計は秒未満を切り捨てて使い、「10 秒を**超えた**」ときに打ち切る。そのため実際には 10〜12 秒になる（試験では 11.0 秒）。
打ち切る前の最後の 1 回が少しでも進めば、そこから計り直す。受け取らない相手への `write` で、24 本のうち 2 本がそうなり、22 秒で閉じた。

### どの会話でも保証すること（`parts/server/specs/Server.antt` の `Serving`）

`serve` は、会話の `async fn` と規則について generic である。この節の約束は、どの会話を渡しても成り立つ。

- 接続ごとに、ほかの接続の記録を除いてつなぐと、`accept` → epoll への登録 → `read`・`write` → `close`（1 回だけ）になっている。会話の途中には、その接続のために開いた file の処理（`openat2`・`read`・`close`）もはさまる。
- どの処理も、そのときの履歴で `Rule` の `allows` が許したもの。閉じるのは、`ends` が許す履歴になったときだけ。
- **時間切れの接続は残らない。** 時計を読んだ周のうちに必ず番が回り、system call を試したうえで、進むか、会話に時間切れを知らせる。
- 眠るのは、開いている接続の最後の system call がどれも EAGAIN のとき。epoll の知らせがあった slot、前の周で譲った slot、時間切れの slot には、次の `epoll_wait` までに必ず番が回る。
- 1 つの番で行う system call は 67 回まで。1 つの接続が、ほかを待たせ続けることはない。

### `echo` が保証すること（`servers/echo/specs/Talking.antt`）

- **いつ見ても**、書いた bytes は読んだ bytes の先頭部分（`servers/echo/proofs/Meaning.antt` の `in_order`）。読むのは、全部を返し終えたときだけ。
- 閉じるのは、最後の `read` か `write` が 1 byte も進まずに終わったとき（切断か失敗か時間切れ）だけ。
- **時間切れになるのは**、ある時刻からずっと EAGAIN が続き、最後の system call の時刻がその 10 秒より後だったときだけ（`Meaning.antt` の `timed_out`）。

### `web`: HTTP の会話を `async fn` で書く

`httpd/parts/connection`（消した。git の tag `epoll-server` にある。下の表や、`parts/server` の注釈にある `httpd/servers/epoll`・`httpd/parts/talk` も同じ）では、同じ会話を手書きの状態機械で書いていた。「いまどこまで進んだか」を struct の field に入れ、呼ばれるたびに続きを選ぶ形である。
`web` では、上から順に読める。受け取る `receive` と送る `send` も、ふつうの関数のように分けられた。

```rust
loop {
    let mut input = [0; ROOM];
    let mut stays = false;
    let is_sent = match receive(&mut stream, &mut input).await {
        Received::Whole(size) => {
            let request = input.split_at(size).0;
            stays = persists(request);
            let mut place = [0; 101];
            match wanted(request, &mut place) {
                Some((name, with_body)) => send_file(&mut stream, stays, request, name, with_body).await,
                None => send(&mut stream, respond(stays, request)).await,
            }
        }
        Received::Late => send(&mut stream, &REQUEST_TIMEOUT).await,
        Received::Gone => return stream,
    };
    if !is_sent || !stays {
        return stream;
    }
}
```

保証すること（`servers/web/specs/Talking.antt` の `WebRule`・`WebEnds`）:

- **いつ見ても、送った bytes は、届いたリクエストへの正しい応答を順に並べたものと、今のリクエストへの応答の先頭部分である**（`servers/web/proofs/Meaning.antt` の `in_turn`）。
  どのリクエストにどの応答が正しいかは、`httpd/parts/answers` の仕様をそのまま使う。
- **リクエストの境目は、届いた bytes だけで決まる**（`servers/web/proofs/Boundaries.antt`）。上の約束は「うまく区切れば、正しい応答の並びになっている」という形なので、
  区切り方が 2 通りあると、誤った区切りまで認めてしまう。そうならないことを、仕様だけを相手に証明した。
  - `same_boundaries`: 区切り方が 2 つあれば、一方は、他方を途中で止めたものである。
  - `same_next`: 今のリクエストへの応答は、その後ろに何が届いていても同じ（`stays` が同じなら）。
  - `one_way`: 次を読むときまでに送ったものは、届いた bytes と、そのとき file から読めた中身だけで 1 つに決まる。何回に分かれて届いたかにはよらない。
- 読むのは、前の応答を全部送り終えていて、今のリクエストがまだそろっていないときだけ。応答を書き始めるのは、そろってから。
- 次のリクエストへ進むのは、ちょうど 1 リクエスト分だけ届いていて、client も続けてよいと言っているときだけ（request smuggling の入り込む場所がない）。
- **待つ時間と受信の時間は、別々に 10 秒まで**（`servers/web/proofs/Timing.antt` の `in_time`）。応答 1 つの送信も、全体で 10 秒まで。
  - まだ 1 byte も届いていないなら、待ち始めた時刻から 10 秒を超えて待つことはない。
  - 途中まで届いているなら、**最初の bytes が届いた時刻**から 10 秒を超えて待つことはない。少しずつ届いても、計り直さない。
- **1 本の接続で応答するのは 1000 個まで**（`Talking.antt` の `most_requests`、`Meaning.antt` の `in_turn`）。1000 個目の応答で `Connection: close` と伝えて閉じる。
- **接続の長さにも上限がある**（`Timing.antt` の `starts_young`・`heard_is`）。2 つ目からのリクエストを待ち始めるのは、
  直前のリクエストが、受け付けから 1 時間以内に届き終わっていたときだけ。超えていたら、その応答で `Connection: close` と伝えて閉じる。
- 1 byte も進まずに終わった処理（切断・失敗・時間切れ）のあとは、もう読まない。
- 408 を送るのは、リクエストの途中で時間切れになったときだけ。待っているだけの接続は、黙って閉じる。
- 閉じるのは、処理が進まなくなったときか、`Connection: close` と伝えた応答を送り終えたときだけ。

#### file の配信

`fetch` は、上から順に「開く → 読み終えるまで繰り返し読む → 閉じる」と書いてある。ただし、system call は 1 回ずつ実行器に頼む。
`httpd/parts/files` の `fetch` は、同じことを 1 つの番の中で一度に行う。

- 大きい file を読んでいる途中でも、64 回ごとにほかの接続へ順番が回る。1 つの番の上限（67 回）も、そのまま成り立つ。
- 開くのは、**そろったリクエストが `wanted` で指している名前だけ**。path はどれも `public/` に、配信してよい名前を続けたもの（`servers/web/proofs/Files.antt` の `only_public`）。
- **返す中身は、その接続のために実際に読んだ bytes そのもの**（`Talking.antt` の `Answers`）。終わりまで読む前に全体とみなすことも、読み取りの失敗を隠すこともない。
- **開いた file は、ちょうど 1 回ずつ閉じる**（`Files.antt` の `balanced`・`all_closed`）。成功した `openat2` の数は、いつ見ても、`close` の数と今開いている数（0 か 1）の和に等しい。
- **file を開いたまま、接続の読み書きを待つことはない。** 読み終えて閉じてから、応答を送り始める。受け取りの遅い相手が、file を開いたままにさせることはできない。
- file の処理の間に時間切れの計算が狂うことはない（`Timing.antt`）。

65,536 bytes 以上の file には 500 を返す。1 回に読み書きするのは 512 bytes なので、64 KB の file では約 130 回ずつになる。
中身と応答を置く場所（合わせて約 130 KB）は、file を返すときだけ heap に取る。

`httpd/` にあって `web` にまだないもの: アクセスログ、SIGTERM での終了。

大きさの比較（会話の部分だけ。どちらも空行と注釈を含む。できることが違うので、目安にとどまる）:

| | コード | 仕様と証明 |
|---|---|---|
| `httpd/parts/connection`（状態機械。ログ・リクエスト数の上限も含む。file を読む部分は別） | 244 行 | 約 1,300 行 |
| `web`（`async fn`。file を読む部分も含む） | 204 行 | 約 1,700 行（うち約 640 行は、境目・時間・file についての定理） |

### server を会話から切り離せた理由

- 会話は closure で渡す（`serve(ADDRESS, &|stream: Stream<Web>| converse(stream))`）。契約は、Rattle が本体から導く。
- `serve` が会話に求めるのは 1 つだけで、「終わったとき、頼みっぱなしの処理がなく、規則の `ends` が成り立つこと」。途中の読み書きは、`Stream` の `requires` が見張っている。
- `echo` を書き直すと、コードは 290 行あまりから 54 行になった。server の証明（約 1,400 行）は、1 回書けばどの会話にも使える。

### 保証しないこと

- いつか終わること、実時間での速さ、相手に届いたこと（`write` が受け付けた数までしか分からない）。
- 番の中で必ず system call を行うこと。`async fn` が何も頼まずに待つと、`BUDGET` を空回りで使う（`echo` と `web` はそうしないが、証明には入れていない）。
- 33 本目の接続が待つ長さ。黙っている接続で埋まっただけなら 10 秒ほどで空くが、話し続ける 32 本があれば、空くまで待つ（`web` では、長くて 1 時間あまり）。
- 会話全体の長さ。`echo` は 1 回ごとに計り直すので、9 秒に 1 byte ずつ送る相手は切られない。`web` の上限は、次のリクエストを待つかどうかを決めるときに見る。受信や送信の途中で 1 時間を超えても、その 1 往復は最後まで続ける。
- `web`: 接続を閉じるまでに、何個のリクエストに応答するか。2 つまとめて届くと、1 つ目にだけ応答して閉じ、1 つずつ届けば両方に応答する。
- `web`: 前段の proxy も同じ場所で区切ること。証明したのは、この仕様の読み方が 1 通りであることだけである。
- `web`: 早めに閉じないこと。上限に達する前に `Connection: close` と伝えて閉じても、約束は破れない。
- `web`: 相手ごとの接続の数。1 つの相手が 32 本を全部使える（nginx では `limit_conn`）。
- `web`: 途中で時間切れになったとき、必ず 408 を送ること。黙って閉じても、約束は破れない（履歴からは、408 の送信が時間切れになった場合と区別できないため）。
- `web`: 大きすぎるリクエスト（4096 bytes 超）への応答を、相手が必ず読めること。読み残しがあるまま閉じるので、応答のあとに RST が届く。`httpd/` と同じ。
- `web`: file の読み取りで全体が止まらないこと。disk が遅ければ、その `read` の間は 1 スレッド全体が止まる（file は epoll で待てない）。nginx も既定では同じで、`aio threads` で別のスレッドに任せられる。
- `web`: file の処理にかかる時間の上限。10 秒の計算には入っていない。
- `web`: file が途中で書き換えられたときに、1 つの時点の中身を返すこと。返すのは「実際に読めた bytes をつないだもの」である。
- `web`: 開いたものが普通の file であること。書き手のいない FIFO を `public/` に置くと、空の file として 200 を返した。
- 時刻の正確さ。印はその周の初めの時刻なので、実際の system call より少し早い。時計が正しく進むことも前提である。
- kernel と epoll 自体の正しさ。「EAGAIN のあと、読めるようになれば知らせが来る」は前提である。

### 証明していなかったために見逃したこと

最初の版は、1 つの接続を EAGAIN になるまで進めていた。上の約束は、番の上限を除いて全部証明できていたが、動かすと、
送り続ける接続が 1 本あるだけで、ほかの接続が 2.8 秒待たされた。**証明は、仕様に書いたことしか見つけてくれない。**
上限を仕様とコードに加えたあとは、同じ条件で中央値 65 μs、最大 205 μs になった。

file の配信でも、同じことがあった。証明が全部通り、返す中身も正しいのに、64 KB の file の 1 往復に **44 ms** かかった。
512 bytes ずつ書くので、Nagle's algorithm（前の分の ACK が届くまで、小さい packet をためる）と、相手の delayed ACK（ACK を 40 ms ほど遅らせる）が重なったためである。
待ち受け用の socket に `TCP_NODELAY` を付けると（Linux では、accept した接続に引き継がれる）、0.92 ms になった。nginx も keep-alive の接続では既定で付ける。

動かして確かめる: `python3 runtime/try_echo.py bazel-bin/runtime/servers/echo/echo`（約 10 秒）と、
`python3 runtime/try_timeout.py bazel-bin/runtime/servers/echo/echo`（timeout。約 20〜30 秒）。port が同じなので、この 2 つは順に動かす。
`web` は `python3 runtime/try_web.py bazel-bin/runtime/servers/web/web`（約 40 秒）。
1 時間の上限だけは、仕様とコードの両方を 3 秒にした版を一時的に作って確かめた（証明は、秒数を変えてもそのまま通った）。
壊した版: `runtime/make_broken.py` が `broken/` に作る（`driver` 24 件、`server` 12 件、`echo` 6 件、`web` 29 件、`tasks` 2 件、`listening` 4 件。すべて拒否される）。

### 速さ（2026-12-20、loopback、32 bytes の往復、1 本）

| | 往復 |
|---|---|
| C の echo（1 本ずつ、`read`・`write` を直接呼ぶ） | 13.5〜13.7 μs |
| 1 本ずつの版（以前の commit `6e7118f`） | 13.7〜13.9 μs |
| epoll 版 | 約 15 μs |

epoll 版では、1 往復ごとに `epoll_wait`、`clock_gettime`、EAGAIN になる `read` が 1 回ずつ増える。timeout を加えても、往復の中央値は変わらなかった（14.9 μs と 15.0 μs）。多数の接続での性能は測っていない。

会話と server を分け、1 回に読み書きする大きさの上限を 64 bytes から 512 bytes にしたあとも、`echo` の往復の中央値は 15.2〜15.4 μs だった。

HTTP の 1 往復（`GET /`、keep-alive、1 本。交互に 2 回ずつ計測）:

| | 中央値 |
|---|---|
| `httpd/servers/epoll`（状態機械。アクセスログを `/dev/null` へ書く） | 14.6〜15.2 μs |
| `web`（`async fn`。ログなし） | 14.7 μs |

file を返す 1 往復（`web`、`TCP_NODELAY` あり）は、12 bytes で 23 μs、65,535 bytes で 0.92 ms だった。

`async fn` にしても、測れるほど遅くはならなかった。ただし `web` は機能が少ないので、同じ仕事の比較ではない。
