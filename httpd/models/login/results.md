# model をわざと間違えた結果

`../gaps.py` が書く。手では直さない。● は気付いたもの。「証明」の列は、証明が通らなくなったもの。

## 手書きの間違い（41 個。どの law も気付かないもの 2 個）

| 間違い | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 証明 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| session の本人を、いつも利用者 1 にする |  | ● |  |  |  | ● |  | ● |  |  |  |  | ● |
| cookie の照合を、先頭が合えばよいことにする | ● |  |  | ● |  | ● | ● |  |  |  |  |  | ● |
| 知らない cookie を、利用者 1 とみなす | ● |  |  | ● |  |  | ● |  | ● |  |  |  | ● |
| token を cookie に入れても通す | ● |  |  | ● |  |  | ● |  |  |  |  |  | ● |
| session の値を bearer に入れても通す | ● |  |  | ● |  |  | ● |  |  |  |  |  | ● |
| client が持ってきた cookie の値で session を始める（固定化） | ● | ● | ● | ● |  | ● | ● |  |  |  |  |  | ● |
| session の値に token を使う |  | ● | ● |  |  |  |  | ● |  |  |  |  | ● |
| session の値に、利用者の番号を使う |  | ● | ● |  |  |  |  | ● |  |  |  |  | ● |
| cookie で login をやり直せる |  | ● | ● |  | ● |  |  |  |  |  |  |  | ● |
| login の値をログに書く |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| login の値を本文にも書く |  |  | ● |  |  |  |  |  |  |  |  |  |  |
| 届いた cookie をログに書く |  |  | ● | ● |  |  |  |  |  |  |  |  | ● |
| 読むたびに、同じ cookie を渡し直す |  |  | ● | ● |  |  |  |  |  |  |  |  | ● |
| 読む応答に、全員の session の一覧を付ける |  |  | ● |  |  |  |  |  |  |  | ● |  |  |
| 知らない cookie には 403 |  |  |  | ● |  |  |  |  |  |  |  |  |  |
| session が 1 つもないときだけ 404 |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| 2 つある cookie の最初を使う | ● |  |  | ● |  |  | ● |  |  |  |  |  | ● |
| 2 つある cookie の最後を使う | ● |  |  | ● |  |  | ● |  |  |  |  |  | ● |
| token と cookie の両方があるとき、cookie を使う | ● |  |  | ● |  |  | ● |  |  |  |  |  | ● |
| token と cookie の両方があるとき、token を使う | ● |  |  | ● |  |  | ● |  |  |  |  |  | ● |
| 別の site からの追加を受ける |  |  |  |  | ● |  |  |  |  |  |  |  |  |
| `Origin` がなければ、追加を受ける |  |  |  |  | ● |  |  |  |  |  |  |  | ● |
| 別の site からの logout を受ける |  |  |  |  | ● |  |  |  |  |  |  |  | ● |
| cookie での追加を、いつも断る |  |  |  |  |  |  | ● |  |  |  |  |  |  |
| 読むのにも `Origin` を求める |  |  |  |  |  |  | ● |  |  |  |  |  | ● |
| login のとき、全員の session を消す |  |  |  |  |  | ● |  |  |  |  |  | ● | ● |
| 上限を、全員の合計で数える |  |  |  |  |  |  |  |  |  |  | ● | ● | ● |
| いっぱいのとき、ほかの人の古い session を消す |  |  |  |  |  | ● |  |  |  | ● | ● |  | ● |
| session の数に上限がない |  |  |  |  |  |  |  |  |  | ● |  |  | ● |
| login の前に、自分の session をすべて消す |  |  |  |  |  |  |  |  |  |  |  | ● | ● |
| login に成功と答えて、session を足さない |  |  |  |  |  |  |  | ● |  |  |  |  | ● |
| login の応答に cookie を付けない |  |  |  |  |  |  |  | ● |  |  |  |  |  |
| logout しても session が残る |  |  |  |  |  |  |  |  | ● |  |  |  | ● |
| logout すると、全員の session が消える |  |  |  |  |  | ● |  |  | ● |  |  |  | ● |
| logout すると、自分のほかの session も消える |  |  |  |  |  |  |  |  | ● |  |  |  | ● |
| 読むと session が終わる |  |  |  |  | ● |  |  |  |  |  |  | ● | ● |
| 自分の site から読んだときだけ、session が終わる |  |  |  | ● |  | ● |  |  |  |  | ● | ● | ● |
| token では読めない |  |  |  |  |  |  | ● |  |  |  |  |  | ● |
| 別の site からの追加を 403 で断るが、session を消す |  |  |  |  | ● | ● |  |  |  |  |  | ● | ● |
| 403 の応答に、本人の番号を書く |  |  |  |  |  |  |  |  |  |  |  |  | ● | ← 気付く law がない
| logout に 200 と答える |  |  |  |  |  |  |  |  |  |  |  |  |  | ← 気付く law がない

## 自動の間違い（型の合うもの 67 個。どの law も気付かないもの 16 個）

- `begin_for: begin_for (user id) token fresh sessions = result (reply «201» nobody (fresh ∷ []) [] []) (make_room id sessions ++ session fresh id ∷ []) → 202`
- `logging_out: cond (is_here from_) (result (reply «204» nobody [] [] []) (without value sessions)) (refused 403 sessions) → 205`
- `logging_out: cond (is_here from_) (result (reply 204 nobody [] [] []) (without value sessions)) (refused «403» sessions) → 404`
- `logging_out: logging_out (user _) nothing _ sessions = refused «401» sessions → 402`
- `logging_out: logging_out (user _) (bearer _) _ sessions = refused «401» sessions → 402`
- `logging_out: logging_out (user _) (two_cookies _ _) _ sessions = refused «401» sessions → 402`
- `logging_out: logging_out (user _) (bearer_and_cookie _ _) _ sessions = refused «401» sessions → 402`
- `reading: reading (user id) sessions = result (reply «200» (user id) [] [] []) sessions → 201`
- `adding: adding (user id) proof from_ sessions = cond (may_change proof from_) (result (reply «200» (user id) [] [] []) sessions) (refused 403 sessions) → 201`
- `adding: adding (user id) proof from_ sessions = cond (may_change proof from_) (result (reply 200 (user id) [] [] []) sessions) (refused «403» sessions) → 404`
- `may_change: may_change nothing _ = «true» → false`
- `may_change: may_change (two_cookies _ _) _ = «true» → false`
- `may_change: may_change (bearer_and_cookie _ _) _ = «true» → false`
- `count id (session _ owner ∷ rest): 「ond (eqb owner id) (suc (count id」の id を owner に`
- `without value (session other id ∷ rest): 「nd (same other value) (without value」の value を other に`
- `logging_in keys fresh (bearer token) sessions: 「begin_for (holder keys token) token」の token を fresh に`
