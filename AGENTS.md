# AGENTS.md

Rattle の実験を手伝うエージェント向けの手引き（使用する各コーディングエージェント共通）。

> 何があるかと動かし方は [`README.md`](./README.md)、各部分が何を保証するかは、それぞれの README と `specs/` に書く。
> ここには開発の決まりだけを書き、重複させない。

## 目的

持ち主が、Rattle（契約と証明を書ける Rust 風の言語）の性質を理解すること。動くものを増やすのは、そのための手段。
**段階ごとに、何を保証し、何を保証しないかを説明する。**

## まず読むもの

**Rattle も AnTT も Rust・Lean・Agda ではない。** 書く前に、該当するスキルを読む。

| 書くもの | 読むもの |
|---|---|
| `.rt`、契約、証明 | `../rattle/skills/rattle/SKILL.md`、続けて下のもの |
| `.antt` | `../rattle/skills/antt/SKILL.md` |

| 知りたいこと | 読む場所 |
|---|---|
| HTTP サーバー（`httpd/`）の作りと保証 | [httpd/README.md](./httpd/README.md) |
| 非同期ランタイム（`runtime/`）の作りと保証 | [runtime/README.md](./runtime/README.md) |
| 標準ライブラリの契約が足りないときの進め方 | [docs/library-contracts.md](./docs/library-contracts.md) |

## 守ること

1. 🔒 **証明を通すために、約束を弱めない。** 契約を弱める、`requires` を強める、`proved = False` や `axioms` を足す、
   はしない。必要なら、先に理由を説明する。
2. 🔒 **題材の元になったリポジトリは変更しない。** 必要なコードはここへ写し、元の file と commit を書き残す。
   `../rattle` は持ち主が管理する Rattle の fork で、標準ライブラリなどを変えてよいのは、
   その変更を `../rattle/FORK.md` に記録したときだけ。信じるもの（`axioms` など）を増やす変更は、先に持ち主に相談する。
3. **bazel は `tools/bazel.sh` か `check.sh` から使う。** メモリの上限を付けるため。同時に動かすのは 1 つだけにする。
4. **証明が通ったら、わざと壊した版を作り、拒否されることを確かめる。** 名前のずれなどではなく、
   狙った誤りで拒否されたことを `broken/results.md` の理由で見る。
5. `httpd/` と `runtime/` に crate を足すときは、実行ファイルなら `servers/`、ライブラリなら `parts/` に置き、その README の一覧も直す。
6. 仕様とコードの注釈は日本語で書く。技術用語は英単語のまま書く。

## law から始める

新しい題材は、証明の前に、満たすべき性質を日本語の law として書く。手順は `../rattle/AGENTS.md` の「law から始める」。要点は次の 5 つ。

1. law には、してはいけないこと、役に立つこと、「述べないこと」を書く。
2. 小さな model を AnTT で書き、わざと間違えた model に、どれかの law が気づくことを確かめる。気づかない間違いは、law の抜け。
   HTTP server の model は `httpd/models/` に置き、`httpd/models/gaps.py` で試す。
3. 一番言いたい性質を model について証明してから、`specs/` と契約に移す。
4. 約束を確かめる補題は、`specs/` の定義を使い回さず、条件を書き下す。同じ定義を使うと、定義の間違いに一緒に引っかかって気付けない。
5. law と、契約・補題の対応を、その部分の README に書く。model の証明と、実装の証明を区別して書く。

## 確かめ方

1. 書いている間は `tools/bazel.sh run //フォルダー:名前.dev` で、1 つの crate だけを検査する。
2. `httpd/` か `runtime/` を変えたら、`make_broken.py` で壊した版を作り直す
   （古いままだと `check.sh` が止まる。置き換える箇所が見つからないときは、`make_broken.py` の側を直す）。
3. `./check.sh フォルダー` で、正しい版が通ることと、壊した版がすべて拒否されることを確かめる。
   約束（`specs/`）か、それを試す補題を変えたら、`tools/weaken_specs.py crate名` も動かす（対象の crate は、この script の `CRATES`）。
4. 動くプログラムは、`httpd/try*.sh`・`runtime/try_*.py` で実際に動かす。**証明が約束しない部分（速さや、早く閉じすぎないことなど）は、
   ここでしか分からない。**
5. 保証の内容が変わったら、同じ変更の中でその部分の README も直す。

CI は、変えた crate と、それに依存する crate の証明だけを検査する。同じ範囲は手元で `./check.sh --changed origin/main` でも検査できる。
全部の検査と動作試験は手元で行う。CI で何が見つからないかは [ci/README.md](./ci/README.md) にある。

## 公開リポジトリであること

コード・文書・commit メッセージに、秘密や、環境を特定する情報（ホスト名・ユーザー名・IP アドレス・実際の絶対パス）を書かない。

## Git の運用

- 試しのコードは、repository の外に保管せず、merge しない branch（`trials`）に commit する。`check.sh` は全部の crate を検査するので、作業中の branch には混ぜない。
- commit は、動作と証明を確かめた区切りで作る。背景や設計の判断は、README か `docs/` に書く。
- PR は merge commit で merge する（squash・rebase はしない）。
- push と force push は、持ち主に頼まれたときだけ行う。
