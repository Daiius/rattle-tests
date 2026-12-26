#!/usr/bin/env bash
# 全部を検査する。broken/ の下は「拒否されるのが正しい」ので、通ってしまったら失敗とする。
#   ./check.sh             全部        ./check.sh httpd io   そのフォルダーだけ（いくつでも）
#   ./check.sh --changed origin/main   その commit から変えた crate と、それに依存する crate だけ
set -uo pipefail
cd "$(dirname "$0")"; mkdir -p out; status=0
if [[ ${1:-} == --changed ]]; then
  list=$(tools/affected.py "${2:?使い方: ./check.sh --changed 比べる commit}") || exit 1
  [[ -n $list ]] || { echo "検査の要る変更はない"; exit 0; }
  mapfile -t tops <<< "$list"; printf '検査する: %s\n' "${tops[@]}"
elif (($#)); then tops=("${@%/}"); else tops=(*/); tops=("${tops[@]%/}"); fi
found=$(find "${tops[@]}" -name BUILD.bazel -not -path 'bazel-*' -printf '%h\n') && [[ -n $found ]] || { echo "検査するものが見つからない" >&2; exit 1; }
mapfile -t all < <(sort -u <<< "$found")

# Rattle は、proofs/ と lemmas/ に .antt 以外のファイルがあるとビルドを断る。vim の .swp がよく当たる。
mapfile -t others < <(find "${all[@]}" -type f \( -path '*/proofs/*' -o -path '*/lemmas/*' \) ! -name '*.antt' | sort -u)
if ((${#others[@]})); then
  echo "proofs/ か lemmas/ に .antt 以外のファイルがあるので、検査できない（エディターで開いたままなら閉じる）:" >&2
  printf '  %s\n' "${others[@]}" >&2; exit 1
fi

# 壊した版が古い元から作られていると、壊した箇所と関係のない理由で拒否されてしまう。
for script in */make_broken.py; do
  area=${script%/*}
  for top in "${tops[@]}"; do
    if [[ $top == "$area" || $top == "$area/broken"* ]]; then python3 "$script" --check || exit 1; break; fi
  done
done

# 例の一覧と、そこから作る証明が食い違っていないか
for top in "${tops[@]}"; do
  case $top in httpd|httpd/examples) python3 httpd/examples/make.py --check || exit 1 ;; esac
done

good=(); bad=()
for p in "${all[@]}"; do case "/$p/" in */broken/*) bad+=("$p") ;; *) good+=("$p") ;; esac; done

if ((${#good[@]})); then
  if tools/bazel.sh build "${good[@]/#///}" > out/good.log 2>&1; then echo "通った: ${#good[@]} 件"
  else status=1; echo "失敗あり（out/good.log）"; grep -E '^error|^    goal' out/good.log | cut -c1-200 | head -40; fi
fi
if ((${#bad[@]})); then
  # Rattle は theorem 1 件に 3,520 MB を予約するが、壊した版が使うのは 1 GB ほど。空きがあれば、2 件ではなく 4 件を並べる。
  # 予約どおりに大きい std の証明は上で済んでいるので、ここだけ増やす。足りずに止まった版は、拒否に数えない（record_refusals.py）
  free=$(awk '/^MemAvailable/ {print int($2 / 1024)}' /proc/meminfo); room=()
  if ((free > 7000)); then room=(--local_resources=memory=14200); fi
  tools/bazel.sh build "${room[@]}" "${bad[@]/#///}" > out/broken.log 2>&1
  python3 tools/record_refusals.py "${bad[@]}" || status=1
fi
exit $status
