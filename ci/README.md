# CI

| workflow | すること |
|---|---|
| `secret-scan` | すべての履歴から秘密を探す |
| `proofs` | **変えた crate と、それに依存する crate だけ**、証明を検査する |

`proofs` は `ci/run.sh` を呼ぶだけなので、image があれば手元でも同じことができる。

```sh
ci/run.sh origin/main --cpus 4 --memory 10g
```

## 何を検査するか

`tools/affected.py` が、変わった file から決める。比べる相手は、PR なら base branch、`main` への push なら、
**最後に `proofs` が成功した commit**。途中の run が失敗したり cancel されたりしても、その分は次の run で検査される。

- 変えた（または消した）crate と、`BUILD.bazel` の `deps` をたどってそれに依存する crate。
- 壊した版は、変えた crate 自身の分と、`make_broken.py` の変更で中身が変わったもの。
- `MODULE.bazel`・`ci/image`・`check.sh` など、全体に効くものを変えたときと、比べる commit が分からないときは、
  正しい版をすべてと、手で作った壊した版。
- 文書だけの変更なら、何も検査しない。

そのほか、`make_broken.py` を毎回実行する。コードを変えて壊す場所が見つからなくなっていれば、ここで止まる。

## 何を信じているか

成功が意味するのは「**image の中のコンパイラと、標準ライブラリの検査結果を信じるなら**、証明が通る」ということ。
標準ライブラリは検査し直さない（Rattle の `--define checked=take`。結果は、コンパイラと source の hash で照合される）。
image は `ci/image` に digest で書き、中身が入れ替わらないようにする。

次のことは見つからないので、手元の `./check.sh` と動作試験で確かめる。

- 契約を変えたために、**依存する側の壊した版**が通るようになったこと
- 速さや、早く閉じすぎないことなど、証明が約束しないこと

## image を作り直す

Rattle の commit を上げたときに行う。`../rattle` に、ビルド済みのコンパイラが要る。
`../rattle` は持ち主が管理する fork なので、image には fork の source（`FORK.md` に記録した変更を含む）が入る。image は private で、CI は `github.token` で login して pull する。

```sh
ci/build_image.sh 作業フォルダー                                      # 作る
RATTLE_IMAGE=rattle-ci:<commit> ci/run.sh all --cpus 4 --memory 10g   # 試す
ci/build_image.sh 作業フォルダー --push                               # ghcr.io へ送り、ci/image を書き換える
```

大きさは、pull するときに約 1.2 GB、展開して約 6 GB（commit 3237c1496）。多くは標準ライブラリの検査結果（約 3 GB）と、
Bazel が解析のために download する Rust の toolchain など（約 1.1 GB。検査中に Rust の compile はしていない）である。
