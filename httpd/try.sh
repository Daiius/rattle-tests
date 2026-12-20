#!/usr/bin/env bash
# 証明済みのサーバーを 127.0.0.1 だけで待ち受け、curl で確かめて止める
set -u; cd "$(dirname "$0")/.."; P=${PORT:-18080}; U=http://127.0.0.1:$P
systemd-socket-activate --listen=127.0.0.1:$P --accept --inetd "$PWD/bazel-bin/httpd/servers/server/server" 2>/dev/null & pid=$!
trap 'kill $pid' EXIT; sleep 1
s() { printf '%-28s %s\n' "$1" "$2"; }
for p in / /health /nothing /../../etc/passwd '/%0d%0aSet-Cookie:x=1'; do s "GET $p" "$(curl -s -m 5 --path-as-is -o /dev/null -w '%{http_code} %{size_download}B' "$U$p")"; done
s "POST /" "$(curl -s -m 5 -d a=1 -o /dev/null -w '%{http_code}' $U/)"
s "5000 バイトのヘッダー" "$(curl -s -m 5 -H "X: $(printf 'a%.0s' {1..5000})" -o /dev/null -w '%{http_code}' $U/ ; echo " curl=$?")"
s "1 バイトずつ送る" "$( (printf 'GET /health HTTP/1.1\r\n\r\n' | while IFS= read -r -n1 -d '' c; do printf %s "$c"; sleep 0.01; done; sleep 0.3) | nc -w 2 127.0.0.1 $P | head -1)"
s "途中で切断" "$(printf 'GET / HT' | nc -q 0 -w 2 127.0.0.1 $P | wc -c) バイト返却"
bad=0; for i in $(seq 200); do head -c $((RANDOM % 6000)) /dev/urandom | bazel-bin/httpd/servers/server/server > /dev/null; [ $? -le 1 ] || bad=$((bad+1)); done; s "乱数入力 200 回の異常終了" $bad
curl -si -m 5 $U/
