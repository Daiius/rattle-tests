#!/usr/bin/env bash
# main.rs を rustc と rattle（証明なし）の両方でビルドし、出力を比べる
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd); out=$here/out; mkdir -p "$out"
rustc --edition 2024 -O -o "$out/rust" "$here/step1/src/main.rs"
cd ~/sources/rattle/rattle; L=library
build/rattle build --unproved --crate-name next_tick --output "$out/rattle" \
  --library-crates core,os,access,heap,global,alloc,std \
  core=$L/core/src/lib.rt os=$L/os/src/lib.rt,core access=$L/access/src/lib.rt,core,os \
  heap=$L/heap/src/lib.rt,core,os,access global=$L/global/src/lib.rt,core alloc=$L/alloc/src/lib.rt,core,global \
  std=$L/std/src/lib.rt,core,os,access,heap,global,alloc "next_tick=$here/step1/src/main.rs,core,std"
"$out/rust" > "$out/rust.txt"; "$out/rattle" > "$out/rattle.txt"
cat "$out/rattle.txt"; diff "$out/rust.txt" "$out/rattle.txt" && echo "rustc 版と出力が一致"
