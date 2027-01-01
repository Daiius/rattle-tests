# `web_file` で証明すること

`web_file` の仕様は code と同じくらい長く、1 手ずつの動きを書き写した部分が多い。短い文で言える、破れると困る性質に絞る。
ほかの動きは、動かす試験（`httpd/try*.sh`）で確かめる。**これは予定であり、まだ仕様は変えていない。**

## law

1. **他人の note を見せない。** 本人への応答は、本人が自分の token で追加した note だけから決まる。
2. **token のない人に、何も教えない。** note の場所への応答は、note によらず同じ 401。
3. **どんなリクエストが来ても、panic で落ちない。**
4. **`public/` の外の file を返さない。** 開くのは、届いたリクエストが指す、`public/` の中の名前だけ。
5. **決めた種類のほかの system call をしない。** 待ち受けるのは 127.0.0.1 の決まった port だけで、file には書かない。

| law | いま |
|---|---|
| 1 | 証明済み（`proofs/Privacy.antt` の `only_mine`） |
| 2 | 証明済み（`nothing_to_strangers`） |
| 3 | まだ。server 全体に `#![never_panics]` を付けると、残る goal は `main` の 4 件（会話の `poll` と片付け） |
| 4 | 証明済み（`Wants`、`proofs/Naming.antt`） |
| 5 | 証明済み（`IsNext`・`IsSetup`） |

## 仕様の仕分け（`specs/Rules.antt`）

残すもの:

| 仕様 | どの law のため |
|---|---|
| `Heard`・`CameFrom`・`IsNoteAnswer`・`Responds` | 1・2。file や決まったページの応答も残す。自由にすると、そこから note が漏れうる |
| リクエストの区切り（`Between`・`Hearing`・`Saying` の、時計と個数を除いた部分） | 1。同じ接続でも、リクエストごとに送り主が違うことがある。前の人の token で次の人に答えてはいけない |
| `Wants`・`OpensFile`・`open_flags` | 4 |
| `IsSetup`・`address`・`IsNext` の呼び出しの種類 | 5 |

試験に回すもの。1 つずつ外し、そのたびに law 1〜5 の補題が通ることと、壊した版の扱いを確かめる:

| 順 | 仕様 | 外すと言えなくなること |
|---|---|---|
| 1 | 終わり方（`Phase`・`Exits`・`MayStop`） | 頼まれたら受け付けず、全部閉じてから 0 で終わる |
| 2 | アクセスログ（`IsLog`・`HasLogged`・`MayLog` の行の数と順） | 1 応答に 1 行だけ書く |
| 3 | 読み捨て（`Draining`・`MayDrain`・`MayShut`） | 閉じる前に残りを読み捨てる |
| 4 | 時間切れ（`is_late`・`started`・`last`）と、応答の個数（`served`・`MayStay`） | 10 秒で打ち切る、100 個で閉じる |
| 5 | `Date`・`Last-Modified`・条件付きの応答（`Dated`・`IsRight`） | 日付と 304・412 が正しい |

## 気をつけること

- 外したあとも、**ログと読み捨ての口から note や応答が漏れないこと**は残す。「標準出力への write は自由」とだけ書くと、descriptor が 1 の接続への write まで許してしまう。
- 細かい仕様は、branch を分ける前の commit に残る。
- law 1〜5 を狙って壊した版は残す。試験に回した性質の壊した版は、対応する試験があることを確かめてから外す。

## 述べないこと

自分の note が全部見えること、保存、応答までの時間、メモリ不足や stack の使いすぎで止まること、盗まれた token、Linux の正しさ。
