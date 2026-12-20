#!/usr/bin/env bash
# bazel を、メモリ上限つきの cgroup の中で動かす。 例: tools/bazel.sh run //scheduler/task:task.dev
#   --stop で常駐サーバーを止める。環境変数 MEM(既定 10G) と SWAP(既定 6G) で上限を変えられる。
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
cd "$(dirname "$0")/.."
if [ "${1:-}" = --stop ]; then exec bazel shutdown; fi
exec systemd-run --user --scope --quiet --collect \
  -p MemoryMax="${MEM:-10G}" -p MemorySwapMax="${SWAP:-6G}" -p CPUWeight=20 \
  nice -n 15 bazel "$@"
