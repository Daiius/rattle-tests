#!/usr/bin/env bash
# 全部を検査する。broken/ の下は「拒否されるのが正しい」ので、通ってしまったら失敗とする。
#   ./check.sh             全部        ./check.sh httpd   そのフォルダーだけ
set -uo pipefail
cd "$(dirname "$0")"; top=${1:-}; top=${top%/}; mkdir -p out; status=0
mapfile -t all < <(find ${top:-*} -name BUILD.bazel -not -path 'bazel-*' -printf '%h\n' | sort)

# Rattle は、proofs/ と lemmas/ に .antt 以外のファイルがあるとビルドを断る。vim の .swp がよく当たる。
mapfile -t others < <(find "${all[@]}" -type f \( -path '*/proofs/*' -o -path '*/lemmas/*' \) ! -name '*.antt' | sort -u)
if ((${#others[@]})); then
  echo "proofs/ か lemmas/ に .antt 以外のファイルがあるので、検査できない（エディターで開いたままなら閉じる）:" >&2
  printf '  %s\n' "${others[@]}" >&2; exit 1
fi

# 壊した版が古い元から作られていると、壊した箇所と関係のない理由で拒否されてしまう。
if [[ -z $top || $top == httpd || $top == httpd/broken ]]; then python3 httpd/make_broken.py --check || exit 1; fi
if [[ -z $top || $top == runtime || $top == runtime/broken ]]; then python3 runtime/make_broken.py --check || exit 1; fi

good=(); bad=()
for p in "${all[@]}"; do case "/$p/" in */broken/*) bad+=("$p") ;; *) good+=("$p") ;; esac; done

if ((${#good[@]})); then
  if tools/bazel.sh build "${good[@]/#///}" > out/good.log 2>&1; then echo "通った: ${#good[@]} 件"
  else status=1; echo "失敗あり（out/good.log）"; grep -E '^error|^    goal' out/good.log | cut -c1-200 | head -40; fi
fi
if ((${#bad[@]})); then
  # 「証明の失敗」で止まったものだけを数える。設定の誤りなどで止まったものは、拒否とは認めない。
  tools/bazel.sh build "${bad[@]/#///}" > out/broken.log 2>&1; refused=0
  for p in "${bad[@]}"; do
    if grep -qE "Checking the (theorem|contracts) of //$p:.* failed" out/broken.log; then refused=$((refused + 1))
    else status=1; echo "拒否されていない: $p"; fi
  done
  echo "正しく拒否された: $refused / ${#bad[@]} 件"
  # 開始地点と結果を broken/results.md に残し、中間生成物は消す。
  python3 tools/record_refusals.py "${bad[@]}" || status=1
fi
exit $status
