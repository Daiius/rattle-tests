# 標準ライブラリの契約を、外から補いたくなった 2 つの場面

Rattle で server を作って一番苦労したのは、証明そのものより「標準ライブラリの部品が、必要な約束をしてくれない」ことだった。
原因は 2 種類あり、欲しい言語機能も違う。確かめたのは commit `3237c1496`（2026-12-20）。

前提になる規則は 1 つ。**呼び出す側の証明で使えるのは、呼び出し先の契約だけで、本体は見えない。**
本体を書き換えても呼び出す側の証明が壊れない、という利点の裏返しでもある。

| | パターン 1 | パターン 2 |
|---|---|---|
| 困ったこと | 本体は満たしているのに、**契約に書かれていない** | 契約は十分に詳しいが、**使いたい形と合わない** |
| 出会った場所 | `std::net::TcpStream`（`httpd/`） | `std::os::linux::read`・`write`（`runtime/`） |
| 欲しくなった機能 | 契約をあとから足す（`extend ensures`） | 自分の crate で、system call を土台から包み直す |
| 今回の進み方 | 1 段下の部品を使う | IO を実行器に任せ、ghost state で結ぶ |

## パターン 1: 満たしているはずの性質が、契約にない

`TcpStream::read` の中身は `read` を呼ぶだけの薄い包みである。しかし契約にあるのは、読んだ bytes 数の上限くらいで、
`#[unconfined]`（どんな IO をするか分からない）が付いている。そのため、次の約束は拒否される。

```rust
pub fn once(stream: &mut TcpStream, buffer: &mut [u8]) -> bool
    always io { specs.Own (specs.AtMostOne io.old) io.log }   // system call は多くて 1 回
{
    stream.read(buffer).is_ok()
}
```

```
error: the function around this uses `std::net::tcp::impl-Read-for-TcpStream::read`,
       which may do any IO, under clauses about IO
```

同じ関数を 1 段下の `linux::read(descriptor, buffer)` で書くと、証明を 1 行も書かずに dev の検査を通った。
足りないのは性質でも証明の力でもなく、**公開された契約**である。

### 欲しい機能: `extend ensures`（この構文は存在しない）

```rust
extend fn TcpStream::read(&mut self, buffer: &mut [u8])
    ensures io { /* この descriptor への read を 1 回、記録に足す */ }
```

- **嘘は入らない。** 本体に対して証明し直すので、成り立たない性質を足せば拒否される。検査なしで信じる `axioms` とは違う。
- **代償は、本体への依存。** ライブラリが契約を守ったまま中を書き換えても、足した証明は壊れうる。
  契約で隔てる利点を一部手放すので、依存する version を固定して使うのが前提になる。
- 本体が呼ぶ非公開の関数も `#[unconfined]` なら、そこまで順に足していくことになる。1 行足せば済むとは限らない。
- `#[unconfined]` の印も外す必要がある。`ensures` を足すだけでは足りない。

### 今回どうしたか

`TcpStream` をやめ、file descriptor の番号を直接持って `linux::*` を呼んだ。
失ったのは、`drop` で自動的に閉じること、割り込みでのやり直しなど、包みが引き受けていた配慮である。
閉じ忘れがないことは、型ではなく `Serving` の証明で示している。

## パターン 2: 契約はあるのに、形が合わない

`linux::read` の契約は、行った system call を正確に書いている。ただし「**program 全体の記録**に 1 件足す」という形である。

```
always io { … AppendsWithin (request "read" [ descriptor, … ]) … io.old … io.log }
ensures io { … Appends (request "read" [ descriptor, … ]) io.old io.new … }
```

`async fn` では、この形を使えない。

- `async fn` には `always io`・`ensures io` を書けず、書けるのは普通の `requires`・`ensures` だけである。
- 中断している間に、ほかの接続が記録を伸ばす。「全体の記録が 1 件増えた」と言っても、自分の分とは限らない。

必要なのは「**この接続の分**の記録を自分が持ち、そこに 1 件足す」という形である。それなら普通の `ensures` で書ける。
file には、その形の `std::fs::logged::Logged` がある。`runtime/parts/pieces/` で、中断をはさむ `async fn` でも使えることを確かめた。
しかし socket 版は見つからなかった。同じものを自分の crate で作ろうとすると、入り口で止まる。

```
error: only `core`, `alloc`, `os` and `std` can declare this
  | unsafe fn raw_read(descriptor: u32, start: *mut u8, size: usize) -> isize;     （#[system_call = "read"]）
```

### なぜ `extend ensures` では足りないか

`linux::read` に隠れた性質があるわけではない。「全体の記録」から「自分の分だけの記録」を切り出すには、
記録の持ち方を変えた**別の関数と型**を、生の system call の上に作る必要がある。約束を足すのではなく、土台の取り方を変える話である。

### 欲しい機能

- **案 A**: 標準ライブラリに、`Logged` と同じ仕組みの socket 版がある。仕組みは揃っているので、素直な追加に見える（未確認）。
- **案 B**: 利用者の crate でも `#[system_call]` を宣言できる。`unsafe` や build の設定で明示する形が考えられる。
  kernel が宣言どおりに動くことは証明できない前提なので、**信じるものが増える**。std に限る今の規則には、監査する場所を絞る意味がある。

### 今回どうしたか

`async fn` に IO をさせるのをやめた。`Stream` は頼みごとを置くだけで、普通の関数である `Driver` が system call を行う。
両側は接続の履歴を ghost state として持ち合い、必ず一致する（`runtime/parts/driver/`）。

| 得たもの | 払ったもの |
|---|---|
| std に手を入れず、接続ごとの約束まで証明できた | `runtime/parts/driver/` の受け渡しと ghost state を自分で作り、証明した |
| `async fn` が頼める処理を、規則（`Rule`）で縛れる | bytes を 1 回余分に写す。往復への影響は約 0.1 μs（`runtime/README.md`） |
| timeout も、返事の 1 つとして足せた。HTTP の会話も同じ土台に載った（`runtime/servers/web/`） | 処理を増やすたびに、`Errand` と `Driver` の両方を広げる |

「std にない保証でも、外側で組み立てられることがある」という例になった。ただし回り道であり、案 A があれば要らなかった部分も多い。

## 次に同じことで困ったら

1. 約束を拒否されたら、まず相手の契約を読む。`#[unconfined]` ならパターン 1 を疑う。
2. 契約の付いた別の版を探す（`fs::logged::Logged` など）。
3. 1 段下の部品（`std::os::linux::*`、`io::read`）の契約で足りるか見る。**たいていはここで済む。**
4. 契約は詳しいのに形が合わないなら、パターン 2。IO をする場所を移せないかを考える。
5. それでも足りなければ、必要な部分を写して自分の契約を付ける。元の file と commit を書き残す。

標準ライブラリの手元の複製に契約を足す道もあるが、試していない。std の検査をやり直し、以後の更新にも追随することになる。
