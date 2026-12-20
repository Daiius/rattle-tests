#!/usr/bin/env bash
# bazel を、メモリ上限つきの cgroup の中で動かす。 例: tools/bazel.sh run //scheduler/task:task.dev
#   --stop で常駐サーバーを止める。環境変数 MEM(既定 10G) と SWAP(既定 6G) で上限を変えられる。
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
cd "${BAZEL_DIR:-$(dirname "$0")/..}"   # ci/build_image.sh は、写した Rattle の中で使う
if [ "${1:-}" = --stop ]; then exec bazel shutdown; fi
# CI の container には systemd がない。上限は container の側で付ける。設定は image が用意したものを重ねる。
if [ -n "${RATTLE_BAZELRC:-}" ]; then exec bazel --bazelrc="$RATTLE_BAZELRC" "$@"; fi
exec systemd-run --user --scope --quiet --collect \
  -p MemoryMax="${MEM:-10G}" -p MemorySwapMax="${SWAP:-6G}" -p CPUWeight=20 \
  nice -n 15 bazel "$@"
