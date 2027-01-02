# model をわざと間違えた結果

`../gaps.py` が書く。手では直さない。● は気付いたもの。「証明」の列は、証明が通らなくなったもの。

## 手書きの間違い（33 個。どの law も気付かないもの 0 個）

| 間違い | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 証明 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| どの browser からの callback も受ける（login CSRF） | ● |  |  |  |  |  |  |  |  |  |  |  | ● |
| `state` を見ず、browser だけで決める | ● | ● |  |  |  |  |  |  |  |  |  |  | ● |
| cookie がなければ、browser を確かめない | ● |  |  |  |  |  |  |  |  |  |  |  | ● |
| `state` を使っても捨てない |  | ● |  |  |  |  |  |  |  |  |  |  | ● |
| `state` は、答えが来るまで使えるままにする |  | ● |  |  |  |  |  |  |  |  |  |  | ● |
| callback が 1 つ来ると、全員の途中の login を捨てる |  |  |  |  |  |  |  |  | ● |  |  |  | ● |
| 間違った callback が来ると、途中の login をすべて捨てる |  |  |  |  |  | ● |  |  | ● |  |  |  | ● |
| 間違った browser なら 403 と答える |  |  |  |  |  | ● |  |  |  |  |  |  | ● |
| verifier を、provider への address に書く |  |  |  |  | ● |  |  | ● |  |  |  |  |  |
| `state` を、login 用の cookie にも使う |  |  |  |  |  |  |  | ● |  |  |  |  | ● |
| 答えの番号を確かめない |  |  | ● |  |  | ● |  |  |  |  |  |  | ● |
| 同じ答えを 2 度受け取れる |  |  | ● |  |  | ● |  |  |  |  |  |  | ● |
| 知らない subject を、利用者 1 とみなす |  |  | ● | ● |  |  |  |  |  | ● |  |  | ● |
| 失敗の答えを、利用者 1 とみなす |  |  | ● | ● |  |  |  |  |  | ● |  |  | ● |
| subject を見ず、最初の利用者にする |  |  | ● | ● |  |  |  |  |  | ● | ● |  | ● |
| session の値に `state` を使う |  |  | ● |  |  |  |  |  |  | ● |  |  | ● |
| session の値をログに書く |  |  |  |  | ● |  |  |  |  | ● |  |  |  |
| code をログに書く |  |  |  |  | ● | ● |  |  |  |  |  |  |  |
| verifier をログに書く |  |  |  |  | ● | ● |  |  |  |  |  |  |  |
| login 用の cookie をログに書く |  |  |  |  | ● |  |  | ● |  |  |  |  |  |
| 別の site から login を始められる |  |  |  |  |  |  | ● |  |  |  |  |  | ● |
| 別の site から logout させられる |  |  |  |  |  |  | ● |  |  |  | ● |  | ● |
| logout しても session が残る |  |  |  | ● |  |  |  |  |  |  |  |  | ● |
| logout で、全員の session が終わる |  |  |  |  |  |  |  |  |  |  | ● |  | ● |
| 新しい login で、全員の session が終わる |  |  |  |  |  |  |  |  |  |  | ● |  | ● |
| 途中の login に上限がない |  |  |  |  |  |  |  |  |  |  |  | ● | ● |
| session に上限がない |  |  |  |  |  |  |  |  |  |  |  | ● | ● |
| いっぱいのとき、新しい login を始めない |  |  |  |  |  |  |  |  | ● |  |  |  | ● |
| login の途中で別の人が始めると、前の login を捨てる |  |  |  |  |  |  |  |  | ● |  |  |  | ● |
| answer が来ても session を表に入れない |  |  |  |  |  |  |  |  |  |  | ● |  | ● |
| 答えを待つ間は 1 つしか覚えない（後の callback が前のものを消す） |  |  |  |  |  |  |  |  |  | ● |  |  | ● |
| session が 1 回しか使えない |  |  |  |  |  | ● |  |  |  |  | ● |  | ● |
| 断った callback の本文に `state` を書く |  |  |  |  | ● | ● |  |  |  |  |  |  |  |

## 自動の間違い（型の合うもの 175 個。どの law も気付かないもの 7 個）

- `without_state named (waiting state browser verifier ∷ rest): 「qb state named) (without_state named」の named を state に`
- `without_state named (waiting state browser verifier ∷ rest): 「qb state named) (without_state named」の named を browser に`
- `without_state named (waiting state browser verifier ∷ rest): 「qb state named) (without_state named」の named を verifier に`
- `not_asking at (one ∷ rest): 「cond (eqb one at) (not_asking at」の at を one に`
- `number user (session _ other ∷ rest): 「 (eqb other user) (suc (number user」の user を other に`
- `without sent (session value user ∷ rest): 「cond (eqb value sent) (without sent」の sent を value に`
- `without sent (session value user ∷ rest): 「cond (eqb value sent) (without sent」の sent を user に`
