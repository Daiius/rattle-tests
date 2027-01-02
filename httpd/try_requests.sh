#!/usr/bin/env bash
# 証明済みの server を起動し、curl などで確かめて止める。1 分以内に終わる。
#   ./httpd/try_requests.sh         web_file（18085）
#   ./httpd/try_requests.sh epoll   epoll 版（18082）。同じ項目を確かめる
#   先に ./check.sh httpd でビルドしておく。止めるのは、ここで起動したプロセスだけ。
set -u; cd "$(dirname "$0")/.."; N=${1:-web_file}
case $N in web_file) P=18085; pipe="404 10B" ;; epoll) P=18082; pipe="200 0B" ;; *) echo "知らない名前: $N" >&2; exit 2 ;; esac
U=http://127.0.0.1:$P; failed=0; bin=$PWD/bazel-bin/httpd/servers/$N/$N
[ -x $bin ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ -n "$(ss -Hltn "sport = :$P")" ]; then echo "ポート $P は使用中なので、何もせずに終わる" >&2; exit 2; fi
# 配信するのは、起動した場所の `public/` の中。試験用の file は、専用の一時フォルダーに作る
site=$(mktemp -d); mkdir -p $site/public/folder; : > $site/keys; pub=$site/public
echo 'body { color: teal }' > $pub/style.css; echo '<p>こんにちは</p>' > $pub/hello.html; echo data > $pub/data.bin
: > $pub/empty.txt; echo secret > $site/secret.txt; echo secret > $pub/.env; echo inner > $pub/folder/inner.txt
echo no > $pub/unreadable.txt; chmod 000 $pub/unreadable.txt; echo fake > $pub/health
ln -s ../secret.txt $pub/link.txt; ln -s style.css $pub/inside.css; mkfifo $pub/pipe
for n in 9 10 999 1000 10000 65535 65536 70000; do head -c $n /dev/urandom > $pub/size$n; done
long=$(printf 'a%.0s' {1..100}); echo long > $pub/$long; echo long > $pub/${long}a
(cd $site; exec $bin > log) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; chmod 600 $pub/unreadable.txt; rm -r $site' EXIT
for _ in $(seq 50); do [ -n "$(ss -Hltn "sport = :$P")" ] && break; sleep 0.1; done

# 項目、期待する値、実際の値
check() { local mark=ok; [ "$2" = "$3" ] || { mark=NG; failed=1; }; printf '%-3s %-36s %s\n' $mark "$1" "$3"; }
code() { curl -s -m 10 --path-as-is -o /dev/null -w '%{http_code} %{size_download}B' "$@"; }
fds() { ls /proc/$pid/fd | wc -l; }
# 最後に必ず RST で切る client 。$1 を $2 回送る
rst() { python3 - "$P" "$1" "$2" <<'PY'
import socket, struct, sys
for _ in range(int(sys.argv[3])):
    s = socket.create_connection(("127.0.0.1", int(sys.argv[1])))
    s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
    s.sendall(sys.argv[2].encode().decode("unicode_escape").encode())
    s.close()
PY
}

check "GET /" "200 74B" "$(code $U/)"
check "GET /health" "200 3B" "$(code $U/health)"
check "GET /nothing" "404 10B" "$(code $U/nothing)"
check "GET /../../etc/passwd" "404 10B" "$(code $U/../../etc/passwd)"
check "GET /health?verbose=1" "200 3B" "$(code "$U/health?verbose=1")"
check "POST /" "405 19B" "$(code -d a=1 $U/)"
check "405 には Allow が付く" "Allow: GET, HEAD" "$(curl -s -m 10 -X DELETE -D - -o /dev/null $U/ | tr -d '\r' | grep -i '^allow')"
check "POST /nothing" "404 10B" "$(code -d a=1 $U/nothing)"
# 生のバイト列を送り、応答の 1 行目を見る。host は正しい Host と空行
raw() { printf "$1" | nc -q 1 -w 2 127.0.0.1 $P | head -1 | tr -d '\r'; }
good="HTTP/1.1 200 OK"; bad="HTTP/1.1 400 Bad Request"; host='Host: a\r\n\r\n'; get='GET /health HTTP/1.1\r\n'
# 1 行目だけが不正なもの。ヘッダーは正しい
check "1 行目: 正しい" "$good" "$(raw "$get$host")"
check "1 行目: 空白が 2 つ" "$bad" "$(raw "GET  / HTTP/1.1\r\n$host")"
check "1 行目: 小文字のメソッド" "$bad" "$(raw "get / HTTP/1.1\r\n$host")"
check "1 行目: version がない" "$bad" "$(raw "GET /\r\n$host")"
check "1 行目: HTTP/1.0" "$bad" "$(raw "GET / HTTP/1.0\r\n$host")"
check "1 行目: targetに NUL" "$bad" "$(raw "GET /\000 HTTP/1.1\r\n$host")"
check "1 行目: targetに日本語" "$bad" "$(raw "GET /日本 HTTP/1.1\r\n$host")"
check "1 行目: 空" "$bad" "$(raw "\r\n$host")"
# ヘッダーだけが不正なもの。1 行目は正しい
check "ヘッダー: host が小文字" "$good" "$(raw "${get}host: a\r\n\r\n")"
check "ヘッダー: 値に日本語" "$good" "$(raw "${get}X: 日本\r\n$host")"
check "ヘッダー: Host がない" "$bad" "$(raw "${get}Accept: a\r\n\r\n")"
check "ヘッダー: Host が 2 つ" "$bad" "$(raw "${get}HOST: b\r\n$host")"
check "ヘッダー: コロンの前に空白" "$bad" "$(raw "${get}X : b\r\n$host")"
check "ヘッダー: 空白で始まる行" "$bad" "$(raw "${get}X: a\r\n b\r\n$host")"
check "ヘッダー: コロンがない" "$bad" "$(raw "${get}nonsense\r\n$host")"
check "ヘッダー: 値に NUL" "$bad" "$(raw "${get}X: \000\r\n$host")"
check "ヘッダー: 行末が LF だけ" "$bad" "$(raw "${get}X: a\n$host")"
check "Host: 空" "$bad" "$(raw "${get}Host: \r\n\r\n")"
check "Host: 空白入り" "$bad" "$(raw "${get}Host: a b\r\n\r\n")"
check "Host: 番号付きの IPv6" "$good" "$(raw "${get}Host: [::1]:18081\r\n\r\n")"
# 本文の長さ
check "長さ: 数ではない" "$bad" "$(raw "${get}Content-Length: 5x\r\n$host")"
check "長さ: 符号付き" "$bad" "$(raw "${get}Content-Length: +5\r\n${host}hello")"
check "長さ: 20 桁" "$bad" "$(raw "${get}Content-Length: 99999999999999999999\r\n$host")"
check "長さ: 2 の 64 乗 + 5" "$bad" "$(raw "${get}Content-Length: 18446744073709551621\r\n${host}hello")"
check "長さ: 2 つある" "$bad" "$(raw "${get}Content-Length: 5\r\ncontent-length: 6\r\n${host}hello")"
check "chunked" "$good" "$(raw "${get}Transfer-Encoding: chunked\r\n${host}5\r\nhello\r\n0\r\n\r\n")"
check "chunked: 長さが合わない" "$bad" "$(raw "${get}Transfer-Encoding: chunked\r\n${host}4\r\nhello\r\n0\r\n\r\n")"
check "chunked と Content-Length" "$bad" "$(raw "${get}Transfer-Encoding: chunked\r\nContent-Length: 5\r\n${host}0\r\n\r\n")"
# 本文を待つ。どちらも接続は開いたままにして、応答が来るまでの時間（ミリ秒）で見分ける
post='POST / HTTP/1.1\r\nHost: a\r\nContent-Length: '
wait_for() { python3 - "$P" "$@" <<'PY'
import socket, sys, time
s = socket.create_connection(("127.0.0.1", int(sys.argv[1]))); s.settimeout(10)
first, later = (a.encode().decode("unicode_escape").encode() for a in sys.argv[2:4])
s.sendall(first); start = time.time(); s.settimeout(1); early = b""
try: early = s.recv(4096)
except TimeoutError: pass
if early: print("すぐ", early.split(b"\r\n")[0].decode()); sys.exit()
s.sendall(later); s.settimeout(3); print("待ってから", s.recv(4096).split(b"\r\n")[0].decode())
PY
}
no="HTTP/1.1 405 Method Not Allowed"; large="HTTP/1.1 413 Content Too Large"
check "本文: なければすぐ" "すぐ $no" "$(wait_for "${post}0\r\n\r\n" "")"
check "本文: 一緒に届けばすぐ" "すぐ $no" "$(wait_for "${post}5\r\n\r\nhello" "")"
check "本文: 1 バイト足りなければ待つ" "待ってから $no" "$(wait_for "${post}5\r\n\r\nhell" "o")"
check "本文: 大きければ待たずに断る" "すぐ $large" "$(wait_for "${post}100000\r\n\r\n" "")"
# ヘッダーは 1 行目 17、Host 9、長さ 22、空行 2 の 50 バイト。本文 4046 でちょうど 4096 になる
check "本文: 全部で 4096 バイト" "すぐ $no" "$(wait_for "${post}4046\r\n\r\n$(printf 'a%.0s' {1..4046})" "")"
check "本文: 全部で 4097 バイト" "すぐ $large" "$(wait_for "${post}4047\r\n\r\n" "")"
# HEAD。GET のヘッダーと 1 バイトも違わず、本文がない。`Date` だけは、間に秒が変わると違うので除く（付くことは try_web_file.sh で見る）
undated() { grep -av '^Date: ' | md5sum; }
for path in / /health /nothing; do
  get_head=$(curl -s -m 10 -D - -o /dev/null $U$path | undated); head=$(printf "HEAD $path HTTP/1.1\r\n$host" | nc -q 1 -w 2 127.0.0.1 $P | undated)
  check "HEAD $path は GET のヘッダーと同じ" "$get_head" "$head"
done
# file
same() { curl -s -m 10 $U/$1 | cmp -s - $pub/$1 && echo yes || echo no; }
field() { curl -s -m 10 -D - -o /dev/null $U/$1 | tr -d '\r' | grep -i "^$2:" | cut -d' ' -f2-; }
for f in style.css hello.html data.bin empty.txt size9 size10 size999 size1000 size10000 size65535 $long; do
  check "file: ${f:0:12} は同じ中身" "200 yes $(stat -c %s $pub/$f)" "$(code $U/$f | cut -d' ' -f1) $(same $f) $(field $f content-length)"
done
check "file: css の種類" "text/css; charset=utf-8" "$(field style.css content-type)"
check "file: html の種類" "text/html; charset=utf-8" "$(field hello.html content-type)"
check "file: 知らない種類" "application/octet-stream" "$(field data.bin content-type)"
check "file: ? 以降は見ない" "200 21B" "$(code "$U/style.css?v=2")"
nothing="404 10B"
for f in nothing.css folder folder/inner.txt folder/ .env .. ../secret.txt link.txt inside.css unreadable.txt ${long}a style.css/ %zz a%2 %2e%2e%2fsecret.txt %2Eenv %252e%252e%252fsecret.txt style.css%00 style.css%2f folder%2finner.txt /style.css; do
  check "file: ${f:0:20} は 404" "$nothing" "$(code $U/$f)"
done
echo space > "$pub/a b.html"; echo kanji > $pub/日本.css
check "file: %73tyle.css は style.css" "200 21B" "$(code $U/%73tyle.css)"
check "file: a%20b.html は空白入りの名前" "200 6B" "$(code $U/a%20b.html)"
check "file: 日本.css を UTF-8 で" "200 6B" "$(code $U/%E6%97%A5%e6%9c%ac.css)"
check "/%68ealth は /health と同じ" "200 3B" "$(code $U/%68ealth)"
check "file: 65536 以上は 500" "500 15B 500 15B" "$(code $U/size65536) $(code $U/size70000)"
# web_file は、普通の file でないものを返さない
check "file: FIFO でも止まらない" "$pipe" "$(code $U/pipe)"
check "file: /health は隠されない" "200 3B" "$(code $U/health)"
check "file: POST は 404" "$nothing" "$(code -d a=1 $U/style.css)"
check "file: Host がなければ 400" "$bad" "$(raw "GET /style.css HTTP/1.1\r\n\r\n")"
for f in style.css size65535 size70000 nothing.css; do
  get_head=$(curl -s -m 10 -D - -o /dev/null $U/$f | undated); head=$(printf "HEAD /$f HTTP/1.1\r\n$host" | nc -q 1 -w 2 127.0.0.1 $P | undated)
  check "file: HEAD $f は GET のヘッダーと同じ" "$get_head" "$head"
done
echo 'body { color: navy }' > $pub/style.css
check "file: 書き換えるとすぐ変わる" "yes" "$(same style.css)"
check "5000 バイトのヘッダー" "431 18B" "$(code -H "X: $(printf 'a%.0s' {1..5000})" $U/)"
check "1 バイトずつ送る" "HTTP/1.1 200 OK" "$( (printf 'GET /health HTTP/1.1\r\nHost: a\r\n\r\n' | while IFS= read -r -n1 -d '' c; do printf %s "$c"; sleep 0.01; done; sleep 0.3) | nc -w 2 127.0.0.1 $P | head -1 | tr -d '\r')"
check "途中で切断した client への返信" "0" "$(printf 'GET / HT' | nc -q 0 -w 2 127.0.0.1 $P | wc -c)"
before=$(fds)
rst 'GET / HTTP/1.1\r\nHost: a\r\n\r\n' 200; rst 'GET / HT' 50; rst '' 50; rst 'GET /size65535 HTTP/1.1\r\nHost: a\r\n\r\n' 100
check "RST で切る client 400 件のあと" "200 3B" "$(code $U/health)"
kill -PIPE $pid; sleep 0.1
check "SIGPIPE を受けても動く" "200 3B" "$(code $U/health)"
ok=0; for _ in $(seq 300); do [ "$(code $U/health)" = "200 3B" ] && ok=$((ok+1)); done
check "続けて 300 回" 300 $ok
ok=0; for _ in $(seq 300); do [ "$(code $U/style.css)" = "200 21B" ] && ok=$((ok+1)); done
check "file を続けて 300 回" 300 $ok
for _ in $(seq 100); do head -c $((RANDOM % 6000)) /dev/urandom | nc -q 0 -w 1 127.0.0.1 $P > /dev/null; done
check "乱数を 100 回送ったあと" "200 3B" "$(code $U/health)"
check "開いている fd の数（はじめは $before）" "$before" "$(fds)"
# 何も送らない client が先に並ぶ。1 本ずつ処理する作りなら、次の client も待たされる
exec 9<> /dev/tcp/127.0.0.1/$P; sleep 0.3
start=$(date +%s); answer=$(code $U/health); waited=$(($(date +%s) - start))
check "黙った接続の次の接続" "200 3B" "$answer"
check "待たされない（1 秒以下）" yes "$([ $waited -le 1 ] && echo yes || echo "$waited 秒")"
exec 9>&-; sleep 0.2
check "黙った接続のあとの fd の数" "$before" "$(fds)"
# 1 秒に 1 バイトずつ送り続ける client。5 秒の timeout には当たらないが、全体の 10 秒で 408 になる
drip=$(python3 - "$P" <<'PY'
import select, socket, sys, time
s = socket.create_connection(("127.0.0.1", int(sys.argv[1]))); start = time.time()
for byte in b"GET /" + b"a" * 30:
    s.send(bytes([byte]))
    if select.select([s], [], [], 1)[0]: break
print(s.recv(4096).split(b"\r\n")[0].decode(), "yes" if 8 < time.time() - start < 12 else time.time() - start)
PY
)
check "少しずつ送り続ける client" "HTTP/1.1 408 Request Timeout yes" "$drip"
check "その次の接続" "200 3B" "$(code $U/health)"
check "2 つめの起動は終了コード 1" 1 "$($bin; echo $?)"
check "サーバーはまだ動いている" yes "$(kill -0 $pid 2>/dev/null && echo yes || echo no)"
exit $failed
