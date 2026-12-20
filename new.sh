#!/usr/bin/env bash
# 新しいクレートの雛形を作る。 例: ./new.sh executor/queue        (ライブラリ)
#                                   ./new.sh executor/demo --bin   (実行ファイル)
set -euo pipefail
cd "$(dirname "$0")"; path=${1:?使い方: ./new.sh フォルダー [--bin]}; path=${path%/}; name=${path##*/}
[[ $name =~ ^[a-z][a-z0-9_]*$ ]] || { echo "名前は英小文字・数字・_ にする: $name" >&2; exit 1; }
[ ! -e "$path" ] || { echo "もうある: $path" >&2; exit 1; }
kind=library; root=lib; [ "${2:-}" != --bin ] || { kind=binary; root=main; }
mkdir -p "$path"/{src,specs,proofs}
printf '%s\n' "load(\"@rattle//bazel:rules.bzl\", \"rattle_$kind\")" '' "rattle_$kind(" "    name = \"$name\"," \
  '    deps = ["@rattle//library/std"],' ')' > "$path/BUILD.bazel"
if [ $kind = library ]; then
  printf '%s\n' '#![targets("x86_64-linux")]' '#![total]' '' 'pub fn double(x: u8) -> u8' '    requires { x < 128 }' \
    '    ensures { result ≡ specs.twice x }' '{' '    x + x' '}' > "$path/src/lib.rt"
else
  printf '%s\n' '#![targets("x86_64-linux")]' '' '#[total]' 'fn double(x: u8) -> u8' '    requires { x < 128 }' \
    '    ensures { result ≡ specs.twice x }' '{' '    x + x' '}' '' '#[unconfined]' 'fn main() {' \
    '    println!("{}", double(21));' '}' > "$path/src/main.rt"
fi
printf '%s\n' 'from Prim.Native.Nat use ℕ, ◌*◌' '' 'abbrev pub twice : ℕ → ℕ' 'twice x = 2 * x' > "$path/specs/Lib.antt"
printf '%s\n' 'from RattleGenerated.Prelude use ThisTarget' 'mod proofs ⦃this_target : ThisTarget⦄ where' '' \
  'pub from Rattle.core.specs.Lemmas.Auto use auto as default_tactic' > "$path/proofs/Lib.antt"
echo "作った: $path （検査: ./check.sh $path）"
