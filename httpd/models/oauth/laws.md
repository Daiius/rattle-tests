# OAuth 2.0 の client

**model までで、実装はまだない。** login を、token の代わりに外の provider に任せる。authorization code + PKCE。根拠は RFC 6749・7636・9700（2.1 節、4.5 節、4.7 節、4.11 節、4.12 節）。

## 流れ
1. 利用者が `POST /login` → server は `state`・login 用の cookie・PKCE の `verifier` を乱数から作り、303 で provider へ送る
2. provider が利用者を `GET /callback?code=..&state=..` へ戻す
3. server が code と verifier を provider に送り、本人の番号（subject）を受け取る。**答えを待つ間に、ほかのリクエストが割り込む**
4. subject が起動時の表にあれば、session を始めて cookie を渡す。そのあとは今の session と同じ

## してはいけないこと
1. provider に code を送るのは、この server が始めた login の `state` で、**始めた browser の cookie が付いている** callback だけ。送る verifier は、その login のもの
2. 1 つの `state` で code を送るのは 1 回だけ
3. session を始めるのは、自分が送った code への答えに、表にある subject が書いてあったときだけ。1 つの答えで 1 つだけ
4. note の側に本人 u として渡すのは、u の答えで始めた session の値を名乗り、まだ logout していないときだけ
5. verifier は provider にしか送らない。code・session の値・login 用の cookie を、本文やログに書かない
6. 断る応答は、理由（知らない state、使用済み、別の browser）によらず同じ。断っても何も変えない
7. 別の site のページから login を始めさせない

## 役に立つこと
8. 自分の site からなら login を始められる
9. 正しい browser が正しい `state` を返せば、code を provider に送る。ほかの人の login や、間違った callback が間に入っても変わらない
10. 表にある subject の答えなら session が始まる。それ以外の答えは、どれも同じ断り方
11. 始めた session は、logout するか、その人の新しい login で押し出されるまで使える

## 上限
12. 途中の login は決めた数まで（一番古いものから捨てる）。session は 1 人につき決めた数まで

## 述べないこと
provider が正しいこと、TLS（手前と、provider 側の proxy）、乱数が推測できないこと、browser の動き、盗まれた cookie、応答までの時間。
**途中の login が上限に届くと、ほかの人の login を捨ててしまうこと**（名乗らない人でも始められるので、大量に始めれば妨害できる）。

## 実装の前に決めること・気をつけること
- callback は provider という別の site からの移動なので、`SameSite=Strict` の cookie は付かない。login 用の cookie だけは `Lax` にする
- 同じ理由で、callback の応答から 303 で移った先にも Strict の session の cookie は付かない見込み。callback には 200 のページを返し、そこから自分の site の中を移る（browser で確かめる）
- provider への移動は 303（307 だと、送った本文まで転送する。RFC 9700 4.12 節は provider の側の話だが、同じ理由）
- 戻り先を指定させる引数は作らない（open redirect。4.11 節）。callback のページには `Referrer-Policy: no-referrer` を付ける（code が URL にある）
- provider は 1 つだけ。2 つ以上なら mix-up への対策（`iss`）が要る

## model で証明したこと（`src/History.antt`）
どんな長さの列でも成り立つ。定理の条件が成り立つ例は `src/Examples.antt`。

- `whoever`: cookie の本人は、自分の browser で始めた login の callback への、provider の答えにあった人（law 4 のうち、logout のほか）
- `only_ours`: code を送るのは、始めた browser からの、この server の `state` の callback だけ。verifier はその login のもの（law 1）
- `only_once`: 一度使った `state` で、もう code は送らない（law 2）。**`state` の乱数が重ならないことが前提**

ほかは試験だけ。とくに、verifier・code・session の値の漏れ（law 5）は、証明では見ていない。

model に含まないもの: 接続が切れて答えを返せないとき、途中の login の期限、cookie と URL の byte 列、PKCE の hash の計算、provider の答えの読み取り。
provider への接続の失敗と時間切れは「失敗の答え」と同じに扱う。

## 間違えた model で分かったこと（結果は [`results.md`](./results.md)）
- 自動の間違いのうち、最初は 20 個に気付かなかった。足りない入力（上限に届くとき、ほかの人の session が先頭にある列）と、
  足りない law（logout の返事から、session が生きていたかが分かる）を足した。
- いまも気付かない 7 個は、乱数がすべて違えば結果が変わらない書き換え。
- 定理の文に model の `user_of` を使っていたため、知らない subject を利用者 1 とみなす間違いが、証明を通っていた。表の中身で書き下して直した。
