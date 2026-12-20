# このリポジトリでの作業

Rattle も AnTT も Rust・Lean・Agda ではない。書く前に、該当するスキルを読むこと。

| 書くもの | 読むもの |
|---|---|
| `.rt`、契約、証明 | `../rattle/skills/rattle/SKILL.md`、続けて下のもの |
| `.antt` | `../rattle/skills/antt/SKILL.md` |

- 目的は、持ち主が Rattle の性質を理解すること。段階ごとに、何を保証し何を保証しないかを説明する。
- `../rattle` と、題材の元になったリポジトリは変更しない。必要なコードはここへ写す。
- bazel は `tools/bazel.sh` か `check.sh` から使う（実メモリ 13 GiB のホストなので上限を付けている）。
- 証明を通すために、契約を弱める、`requires` を強める、`proved = False` や `axioms` を足す、はしない。必要なら理由を説明する。
- 証明が通ったら、わざと壊した版を `broken/` に作り、拒否されることを `check.sh` で確かめる。
- 仕様とコードの注釈は日本語で書く。
