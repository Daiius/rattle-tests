# model（`httpd/models/`）

証明付きの server を書く前に、満たすべき性質（law）を日本語で書き、小さな model で抜けを探したもの。手順は [`../../AGENTS.md`](../../AGENTS.md) の「law から始める」。

**ここにあるのは設計の検査で、実装の保証ではない。** 動く server が何を保証するかは [`../README.md`](../README.md) にある。

| フォルダー | 題材 | 実装 |
|---|---|---|
| [`notes/`](./notes/laws.md) | 自分の note だけが見える API | 済み |
| [`login/`](./login/laws.md) | token で login し、cookie の session で名乗る | 済み |
| [`oauth/`](./oauth/laws.md) | login を、外の provider に任せる（OAuth 2.0 の client） | まだ |

どれも同じ形をしている。

| file | 内容 |
|---|---|
| `laws.md` | law と、述べないこと、分かったこと |
| `src/Model.antt` | model。request（か操作）を受け取り、応答と次の状態を返す純粋な関数 |
| `src/Laws.antt` | law を試す関数。model の関数は使わない（使うと、その間違いに気付けない） |
| `src/Inputs.antt` | 試す入力。`misses` が law ごとの反例 |
| `src/History.antt`（`notes` は `Alone.antt`） | とくに言いたい law の、すべての入力についての証明 |
| `changes.py` | 起こりそうな間違いの一覧 |
| `results.md` | 間違えた model に、どの law と証明が気付いたか |

## 動かし方

`../rattle` に、ビルド済みの `antt` が要る。Bazel は使わない。

```sh
httpd/models/gaps.py           # 全部。約 1 分で、results.md を書き直す
httpd/models/gaps.py oauth     # 1 つだけ
```

最初に、元の model が law を全部満たし、証明が通ることを確かめる。満たさなければ止まる。

`check.sh` と CI は、ここを検査しない。model か law を変えたら `gaps.py` を動かし、`results.md` の差を見る。

気付かない間違いが出たら、次のどれかである。

- law か、試す入力の抜け。足す
- 「述べないこと」に当たる。`laws.md` に書く
- 書き換えても意味が同じ。`laws.md` に理由を書く
