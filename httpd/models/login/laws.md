# token で login し、cookie の session で名乗る

`POST /session` で token を渡すと session が始まり、以後は cookie で本人を決める。`DELETE /session` で終わる。
実装は `parts/logins`・`parts/sessions`・`servers/web_file`。law と契約・補題の対応は [`../../README.md`](../../README.md) にある。

## law（`src/Laws.antt`）
してはいけないこと:

1. note の側に渡る本人は、token か session の持ち主だけ
2. 増える session は、token で login した人の、新しい乱数のものだけ
3. session の値は、その login の `Set-Cookie` だけに出る。本文とログには出ない
4. 本人が決まらなければ、何も付けないときと同じ 401 で、何も変わらない
5. 別の site から（または、どこからか分からない形で）cookie が届いても、追加せず、session も変えない
6. ほかの人の session は変わらない

役に立つことと、上限:

7. 正しい token か cookie なら、note まで届く
8. login すると cookie が渡り、それで読める
9. logout すると、その session では読めない。自分のほかの session は残る
10. session は 1 人 2 つまで（3 つ目の login で、一番古いものが終わる）
11. 応答と自分の session は、ほかの人の session がないときと同じ
12. 読む・追加する・空きのある login で、session が勝手に消えない

## 述べないこと
乱数が推測できないこと、TLS、browser の動き、盗まれた cookie、応答までの時間、再起動で session が消えること、401 のほかの `status` の番号。

## model で証明したこと（`src/History.antt`）
- `whoever`: どんな長さの request の列のあとでも、note の側に本人 `u` として渡る request は、`u` の token を持つか、**`u` の token での login のために引いた値と等しい cookie** を持つ。

ほかの law は試験だけ。`Set-Cookie` の属性、header の読み取り、乱数の重なりは、model に含まない。

## 実装で変えたこと
model は最初の案のままで、次の所が実装と違う。

- login も logout も 200 を返す。logout は、値が表にあってもなくても同じ答え
- 別の site からの追加と logout は、403 で断らず、名乗っていないとみなして 401 を返す。law 4 が単純になる
- 別の site から来たかは `Sec-Fetch-Site` で見る

## 間違えた model で分かったこと（結果は [`results.md`](./results.md)）
- 11 と 12 は、気付かない間違い（上限を全員の合計で数える、login で自分の session を全部消す）から足した。
- 自動の間違いで、token と cookie の比べ方を間違えても気付かないと分かり、`../notes` と同じように直した。
- いまも気付かないもの。手書きの 2 個は、logout の `status` の番号と、403 の応答に本人の番号を書くこと（後のほうは証明が通らなくなる。実装に 403 はない）。
  自動の 16 個は、`status` の番号が 10 個で、残る 6 個は意味の変わらない書き換え（本人がいなければ、その先の分岐には届かない、など）。
