#!/usr/bin/env bash
# CI 用の image を手元で作る。 例: ci/build_image.sh 作業フォルダー [--push]
#   --push を付けると ghcr.io へ送り、ci/image を書き換える（先に docker login ghcr.io が要る）。
#   ../rattle のビルド済みコンパイラを写し、標準ライブラリを検査し直して結果を固め、image に入れる。../rattle は変更しない。
#   作業フォルダー（約 2 GB）に途中のものを残すので、同じフォルダーでもう一度実行すると、検査を省いて続きから進む。
set -euo pipefail
cd "$(dirname "$0")/.."; work=$(mkdir -p "${1:?使い方: ci/build_image.sh 作業フォルダー}" && cd "$1" && pwd)
export PATH="$HOME/.local/bin:$PATH"
commit=$(git -C ../rattle rev-parse --short=9 HEAD); tag=rattle-ci:$commit

# 前の commit や、別のコンパイラで作った途中のものは使い回さない
if [ -d "$work/rattle" ] && { [ "$(git -C "$work/rattle" rev-parse HEAD)" != "$(git -C ../rattle rev-parse HEAD)" ] ||
  ! cmp -s ../rattle/rattle/build/rattle "$work/rattle/rattle/build/rattle"; }; then
  echo "$work は、いまの ../rattle とは別のものから作りかけている。新しいフォルダーを指定する" >&2; exit 1
fi
if [ -n "$(git -C ../rattle status --porcelain)" ]; then echo "../rattle に commit していない変更がある" >&2; exit 1; fi
if [ ! -d "$work/rattle" ]; then
  git clone -q --no-hardlinks ../rattle "$work/rattle"
  mkdir "$work/rattle/rattle/build"; cp ../rattle/rattle/build/rattle "$work/rattle/rattle/build/"
fi
if [ ! -f "$work/rattle/rattle/build/checked.tar.gz" ]; then
  BAZEL_TEST="env BAZEL_DIR=. $PWD/tools/bazel.sh test --local_resources=memory=9000 --local_resources=cpu=12 --curses=no --color=no" \
    bash "$work/rattle/rattle/bootstrap/pack-checked.sh"
  (cd "$work/rattle/rattle" && bazel clean --expunge)
fi

rm -rf "$work/context"; mkdir -p "$work/context/rattle" "$work/context/warm"
# 検査に要らない、git の履歴、Bazel が置いたリンク、数学の証明、例は入れない。要るものを外すと、下の build が失敗する
tar -C "$work/rattle" --exclude=./.git --exclude='./rattle/bazel-*' --exclude=./rattle/build/checked.tar.gz \
  --exclude=./antt/mathlib --exclude=./antt/fixtures --exclude=./rattle/examples -cf - . | tar -C "$work/context/rattle" -xf -
tar -C "$work/context/rattle/rattle/build" -xzf "$work/rattle/rattle/build/checked.tar.gz"
cp ci/ci.bazelrc "$work/context/"
cp -r --parents MODULE.bazel MODULE.bazel.lock .bazelrc .bazelversion tools/bazel.sh next_tick/step3 "$work/context/warm/"

# zstd は gzip より小さく、展開も速い
image=ghcr.io/daiius/rattle-ci:$commit
docker buildx build -f ci/Dockerfile --provenance=false \
  --output "type=image,name=$tag,compression=zstd,force-compression=true,oci-mediatypes=true" "$work/context"
echo "作った: $tag"
if [ "${2:-}" = --push ]; then
  docker tag "$tag" "$image"; docker push "$image"
  docker image inspect "$image" --format '{{range .RepoDigests}}{{println .}}{{end}}' | grep '^ghcr.io/daiius/rattle-ci@' | head -1 > ci/image
  cat ci/image
fi
