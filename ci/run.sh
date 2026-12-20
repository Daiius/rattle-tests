#!/usr/bin/env bash
# image の中で、変えた crate と、それに依存する crate を検査する。CI でも手元でも使う。
#   ci/run.sh 比べる commit [docker run に足す引数...]    例: ci/run.sh origin/main --cpus 4 --memory 10g
#   比べる commit を all にすると、正しい版をすべて検査する。image は ci/image に書いたものを使う（RATTLE_IMAGE で変えられる）。
set -euo pipefail
cd "$(dirname "$0")/.."; base=${1:?使い方: ci/run.sh 比べる commit}; shift
image=${RATTLE_IMAGE:-$(cat ci/image)}; [ -n "$image" ]   # 検査するものがなくても、書き忘れには気づけるように先に読む
# 壊した版は commit していない。壊す場所が見つからなければ、ここで止まる。
for script in */make_broken.py; do python3 "$script"; done
list=$(tools/affected.py "$base")
if [ -z "$list" ]; then echo "検査の要る変更はない"; exit 0; fi
mapfile -t folders <<< "$list"; printf '検査する: %s\n' "${folders[@]}"
exec docker run --rm "$@" -v "$PWD:/work/rattle-tests" "$image" ./check.sh "${folders[@]}"
