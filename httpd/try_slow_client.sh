#!/usr/bin/env bash
# 応答を少しずつしか受け取らない client を、送信全体の timeout（10 秒）で打ち切るかを確かめる。20 秒ほどで終わる。
#   既定の設定では、64 KB の応答は kernel の送信 buffer に全部入り、write が待たされない。
#   そこで、専用の network namespace の中だけで buffer を 4096 byte に絞る。ホストの設定は変えない。
#   引数に epoll を付けると、その版を試す。付けなければ web_file。
set -u; cd "$(dirname "$0")/.."; server=${1:-web_file}
case $server in web_file) export PORT=18085 ;; epoll) export PORT=18082 ;; *) echo "epoll か web_file" >&2; exit 2 ;; esac
export BIN=$PWD/bazel-bin/httpd/servers/$server/$server
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${2:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_slow_client.sh" "$server" inside
fi
ip link set lo up; sysctl -qw net.ipv4.tcp_wmem="4096 4096 4096"
site=$(mktemp -d); mkdir $site/public; : > $site/keys; head -c 65535 /dev/urandom > $site/public/big
(cd $site; exec $BIN > log) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
sleep 0.5
python3 - "$site/public/big" $pid <<'PY'
import os, socket, sys, time
failed = 0; big = open(sys.argv[1], "rb").read(); before = 0
def check(name, good, value):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value)
def fds(): return len(os.listdir(f"/proc/{sys.argv[2]}/fd"))
def ask(path, small=False):
    s = socket.socket()
    if small: s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2048)
    s.connect(("127.0.0.1", int(os.environ["PORT"]))); s.sendall(f"GET {path} HTTP/1.1\r\nHost: a\r\n\r\n".encode()); return s
def rest(s):
    got = b""
    try:
        while more := s.recv(65536): got += more
    except ConnectionError: pass
    return got
def cut(pace):
    """big を pace どおりに受け取る client の接続を、server が閉じるまでの秒数。その間に、別の client が応答を受け取れたか"""
    s = ask("/big", small=True); start = time.time(); time.sleep(0.3); got = 0; held = fds() > before
    o = ask("/health"); other = b"200 OK" in o.recv(4096) and time.time() - start < 1.5; o.close()
    while fds() > before and time.time() - start < 25:
        if pace: got += len(s.recv(pace))
        time.sleep(0.1)
    waited = time.time() - start; got += len(rest(s)); return held and other, waited, got
before = fds()
body = rest(ask("/big")).split(b"\r\n\r\n", 1)[1]
check("write が何回にも分かれても、全部そのまま届く", body == big, f"{len(body)} byte")
other, waited, got = cut(200)
check("少しずつ受け取る client は 10 秒ほどで打ち切る", other and 8.5 < waited < 13.5 and got < len(big), f"{waited:.1f} 秒、{got} byte")
other, waited, got = cut(0)
check("まったく受け取らない client は 10 秒ほどで打ち切る", other and 8.5 < waited < 13.5 and got < len(big), f"{waited:.1f} 秒、{got} byte")
time.sleep(0.2); after = fds()
check("fd の数は元のまま", before == after, f"{before} → {after}")
sys.exit(failed)
PY
