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

## socket では、IO を実行器に任せる（`driver/`・`echo/`）

`async fn` は処理を頼むだけで、system call は普通の関数である実行器が行う。実行器には `ensures io` を付けられる。

```
async fn ── Stream ──[ Mailbox ]── Driver ── read / write（system call）
           頼む・受け取る        引き受ける・返す
```

| 置き場所 | 中身 |
|---|---|
| `driver/src/lib.rt` | `Stream`（async 側の `read`・`write`）、`Driver`（実行器）、`Mailbox`（容量 1 の受け渡し口） |
| `driver/specs/Passing.antt` | 要の `Linked`。両側の履歴のずれは、mailbox にある分だけ |
| `driver/src/share.rt` | 2 者が持ち合って必ず一致する ghost state。実行時には何も残らない |
| `echo/` | 受け取ったものをそのまま返す server（127.0.0.1:18083、1 本ずつ） |

つなぎ方: `Stream` と `Driver` は、接続の履歴（頼んでいる処理、受け取った bytes、送った bytes）をそれぞれ ghost state として持つ。
`async fn` は `Stream` の履歴について普通の `ensures` を書く。実行器は「`Driver` の履歴が増えた分＝実際の system call」を
`ensures io` で約束する。最後に `settled` が、2 つの履歴が同じであることを示す。

### `serve` が保証すること（`echo/specs/Lib.antt` の `Echoed`）

- この接続の処理中に増える system call は、その file descriptor への `read` と `write` だけ。
- 書いた bytes は、読んだ bytes の先頭部分と、順番も中身も同じ。`true` を返したら、全部を返し終えている。

### 保証しないこと

- いつか終わること、速さ、相手に届いたこと（`write` が受け付けた数までしか分からない）。
- 処理の途中の順番。約束しているのは終わったときの合計である。
- `main` の待ち受けと受け付け（`always io { ⊤ }`、つまり何をしてもよいとしか書いていない）。
- 複数の接続。いまは 1 本ずつで、`read` で待つ間は server 全体が待つ。

動かして確かめる: `python3 runtime/try_echo.py bazel-bin/runtime/echo/echo`
壊した版: `runtime/make_broken.py` が `broken/` に作る（`driver` 7 件、`echo` 5 件。すべて拒否される）。

### 速さ（2026-12-20、loopback、32 bytes の往復）

同じ動きの C の echo（`read`・`write` を直接呼ぶ）と比べた。往復は 13.7〜13.9 μs と 13.5〜13.7 μs。
server の CPU 時間は 1 往復あたり user 0.25 μs と 0.15 μs、system 約 7 μs。受け渡しの手間は約 0.1 μs である。
大きなデータと多数の接続では測っていない。
