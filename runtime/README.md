# 小さな非同期ランタイム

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

## 中断をはさんでも「自分の分」は約束できる（`pieces/`）

`always io`・`ensures io` は program 全体の記録についての約束なので、`async fn` には付けられない。
しかし、**file ごとの履歴を値として持つ型**を `&mut` で受け取れば、普通の `ensures` で「この file への呼び出しは、これだけ」と言える。
std の `fs::logged::Logged` がその形で、契約の `MayDo` は「ほかの file がその間に何をしていてもよい」前提で書かれている。

- `pieces/`: `write` →（中断）→ `write` の `async fn` が、ちょうどこの 2 回だけだと証明した。
- `broken/pieces_writes_thrice/`: 3 回書く版。拒否される。
- 約束できるのは**終わったとき**の話。終わる前に捨てられたときは `canceled` に書く。いつか終わることは言えない。
- std で `Logged` を実装しているのは `File` だけで、socket 版は見つからない。同じ型を外の crate で作ることもできない
  （system call を宣言できるのは `core`・`alloc`・`os`・`std` だけ）。socket では次の `driver/` の方法を使う。
  経緯は [`docs/library-contracts.md`](../docs/library-contracts.md)。

## socket では、IO を実行器に任せる（`driver/`・`echo/`）

`async fn` は処理を頼むだけで、system call は普通の関数である実行器が行う。実行器には `ensures io` を付けられる。

```
async fn ── Stream ──[ Mailbox ]── Driver ── read / write（system call）
           頼む・受け取る        引き受ける・返す
```

| 置き場所 | 中身 |
|---|---|
| `driver/src/lib.rt` | `Stream`（async 側の `read`・`write`）、`Driver`（実行器側）、`Mailbox`（容量 1 の受け渡し口）、`Rule`（接続の規則） |
| `driver/specs/Passing.antt` | 要の `Linked`。両側の履歴のずれは、mailbox にある分だけ |
| `driver/specs/Calls.antt` | 外に見せる約束 `Talks`。どの system call も、そのときの履歴で規則が許したもの |
| `driver/src/share.rt` | 2 者が持ち合って必ず一致する ghost state。実行時には何も残らない |
| `echo/` | 受け取ったものをそのまま返す server（127.0.0.1:18083）。1 スレッドで、32 本までの接続を epoll で並行に進める |

つなぎ方: `Stream` と `Driver` は、接続の履歴（頼んでいる処理、受け取った bytes、送った bytes）をそれぞれ ghost state として持つ。
`Stream` の `read`・`write` には「規則（`Rule`）が今の履歴で許す処理であること」という `requires` がある。
そのため実行器は、`async fn` の中身を知らなくても「行う system call は、どれも規則どおり」と `always io` で約束できる。

### 並行に進める仕組み（`echo/src/main.rt`）

- slot ごとに `Running { descriptor, driver, future }` を持つ。future は動かせないので `Pin<Box<F>>` で heap に置く。
- `advance`: `work`（system call を 1 回）→ `poll` → `take`（次の頼みごとを引き受ける）を繰り返す。
  EAGAIN なら頼みごとを引き受けたまま抜け、epoll の知らせが来たら同じ system call からやり直す。
- 1 つの番の読み書きは 64 回まで（`BUDGET`）。使い切ったら順番を譲り、譲った接続がある間は眠らない。tokio の coop budget と同じ考え方。

### timeout（待つ長さの上限）

`async fn` の中では、`stream.read(LIMIT).await` のように秒数を渡すだけである。時間切れも返事の 1 つで、`Answer.is_late` で分かる。

- **数え始め**: その処理が最初に EAGAIN になった時刻。`Driver` が覚えていて、途中で空振りの知らせが来ても数え直さない。
- **打ち切り**: `limit` 秒を超えていたら、もう 1 回だけ system call を試し、それも EAGAIN なら打ち切る。届いたばかりの bytes を捨てない。
- **気付き方**: `main` は 1 周に 1 回だけ時計を読む（nginx と同じ）。時間切れの slot には、epoll の知らせがなくても番を回す。
  眠るのは長くて 1 秒なので、黙っている接続だけでも、1 秒に 1 回は調べる。
- **時刻と記録**: 時計を読むのは接続の外なので、記録の system call 1 つずつに、その周の時刻の印を付けた（`Timed`）。
  「いつから待ち、いつ打ち切ったか」が、接続の記録だけで言える。

時計は秒未満を切り捨てて使い、「10 秒を**超えた**」ときに打ち切る。そのため実際には 10〜12 秒になる（試験では 11.0 秒）。

### `echo` が保証すること（`echo/specs/` の `EchoRule` と `Serving`）

- 接続ごとに、ほかの接続の記録を除いてつなぐと、`accept` → epoll への登録 → `read`・`write` → `close`（1 回だけ）になっている。
- **いつ見ても**、書いた bytes は読んだ bytes の先頭部分（`echo/proofs/Meaning.antt` の `in_order`）。読むのは、全部を返し終えたときだけ。
- 閉じるのは、最後の `read` か `write` が 1 byte も進まずに終わったとき（切断か失敗か時間切れ）だけ。
- **時間切れになるのは**、ある時刻からずっと EAGAIN が続き、最後の system call の時刻がその 10 秒より後だったときだけ（`Meaning.antt` の `timed_out`）。
- **時間切れの接続は残らない。** 時計を読んだ周のうちに必ず番が回り、system call を試したうえで、進むか、閉じる。
- 眠るのは、開いている接続の最後の system call がどれも EAGAIN のとき。epoll の知らせがあった slot、前の周で譲った slot、時間切れの slot には、次の `epoll_wait` までに必ず番が回る。
- 1 つの番で行う system call は 67 回まで。1 つの接続が、ほかを待たせ続けることはない。

### 保証しないこと

- いつか終わること、実時間での速さ、相手に届いたこと（`write` が受け付けた数までしか分からない）。
- 番の中で必ず system call を行うこと。`async fn` が何も頼まずに待つと、`BUDGET` を空回りで使う（`echo` はそうしないが、証明には入れていない）。
- 33 本目の接続が待つ長さ。黙っている接続で埋まっただけなら 10 秒ほどで空くが、話し続ける 32 本があれば、空くまで待つ。
- 会話全体の長さ。上限は `read`・`write` 1 回ごとなので、9 秒に 1 byte ずつ送る相手は切られない（`httpd/` には、受信全体の上限がある）。
- 時刻の正確さ。印はその周の初めの時刻なので、実際の system call より少し早い。時計が正しく進むことも前提である。
- kernel と epoll 自体の正しさ。「EAGAIN のあと、読めるようになれば知らせが来る」は前提である。

### 証明していなかったために見逃したこと

最初の版は、1 つの接続を EAGAIN になるまで進めていた。上の約束は、番の上限を除いて全部証明できていたが、動かすと、
送り続ける接続が 1 本あるだけで、ほかの接続が 2.8 秒待たされた。**証明は、仕様に書いたことしか見つけてくれない。**
上限を仕様とコードに加えたあとは、同じ条件で中央値 65 μs、最大 205 μs になった。

動かして確かめる: `python3 runtime/try_echo.py bazel-bin/runtime/echo/echo`（約 10 秒）と、
`python3 runtime/try_timeout.py bazel-bin/runtime/echo/echo`（timeout。約 20 秒）。port が同じなので、順に動かす。
壊した版: `runtime/make_broken.py` が `broken/` に作る（`driver` 13 件、`echo` 16 件。すべて拒否される）。

### 速さ（2026-12-20、loopback、32 bytes の往復、1 本）

| | 往復 |
|---|---|
| C の echo（1 本ずつ、`read`・`write` を直接呼ぶ） | 13.5〜13.7 μs |
| 1 本ずつの版（以前の commit `6e7118f`） | 13.7〜13.9 μs |
| epoll 版 | 約 15 μs |

epoll 版では、1 往復ごとに `epoll_wait`、`clock_gettime`、EAGAIN になる `read` が 1 回ずつ増える。timeout を加えても、往復の中央値は変わらなかった（14.9 μs と 15.0 μs）。多数の接続での性能は測っていない。
