# rattle-tests

[Rattle](https://github.com/anthropics/rattle)（契約と証明を書ける Rust 風の言語）で、小さなプログラムを作って試す場所。
隣の `../rattle` に clone し、手元でビルドしたコンパイラ（`../rattle/rattle/build/rattle`、commit 3237c1496）を使う。

| コマンド | すること |
|---|---|
| `./new.sh フォルダー [--bin]` | 新しいクレートの雛形を作る |
| `./check.sh [フォルダー]` | 証明を検査する。`broken/` の下は拒否されることを確かめ、理由を `broken/results.md` に記録して、ビルドの中間生成物を消す |
| `./check.sh --changed origin/main` | 変えた crate と、それに依存する crate だけを検査する |
| `tools/bazel.sh run //フォルダー:名前.dev` | 1 つの crate を素早く検査し、残ったゴールを見る |
| `tools/bazel.sh run //フォルダー` | 証明してから実行する |

どれもメモリを 10 GB までに抑えて動く。エラーの全文は `out/*.log` に残る。

## 中身

| フォルダー | 内容 |
|---|---|
| `next_tick/` | cephylas の時刻計算を写し、安全性 → あふれない → 正しさ、と段階的に証明 |
| `io/` | 「`read` 以外のシステムコールをしない」を自分で定義して証明 |
| `httpd/` | 基本的なセキュリティの性質を証明した小さな HTTP サーバー。file と、利用者ごとの note を返す |
| `scheduler/` | 非同期ランタイムの、タスク 1 つの状態遷移（起こし忘れ・二重実行がない） |
| `runtime/` | 小さな非同期ランタイム。`async fn` は処理を頼むだけで、実行器が system call を行う |

## まとめ

- [HTTP server として一般に求められる性質と、確かめた範囲](docs/http-properties.md): 証明・前提つき・試験だけ・未対応に分けた表
- [RFC の要件と、それを守っている補題](docs/rfc-requirements.md): RFC 9110・9112 の MUST を 1 つずつ突き合わせ、満たしていないものを挙げた表

- [`web_file` で証明すること](docs/web-file-guarantees.md): 5 つの law と、証明から試験へ移したもの

## 開発で苦労したこと

- [複数の会話が共有する値について証明する](docs/shared-state.md): いまの値を追うのをやめ、どの値にも出どころがあることを値に持たせる
- [標準ライブラリの契約を、外から補いたくなった 2 つの場面](docs/library-contracts.md):
  契約に書かれていない性質（`TcpStream`）と、契約の形が合わない部品（`linux::read` と `async fn`）

## 置き場所の決まり

- `httpd/` と `runtime/` の中は、**`servers/` が実行ファイル、`parts/` がそれに使われるライブラリ**。一覧と依存の向きは、それぞれの README の先頭にある。
- まず読むのは各クレートの `specs/Lib.antt`。何を保証するかは、ここと契約だけで分かるように書く。
- `broken/` わざと壊した版。**拒否されるのが正しい**。契約が弱すぎないかの確認に使う。
  `httpd/` と `runtime/` の分は commit していない。`python3 httpd/make_broken.py` と `python3 runtime/make_broken.py` で作る（`check.sh` の前に必要）。拒否の理由は `broken/results.md` にある。
- `bugs/` 規則そのものに穴がある版。不具合が起きることを証明しているので、検査は通る。
