#!/usr/bin/env bash
# 応答を少しずつしか受け取らない client を、送信全体の timeout（10 秒）で打ち切るかを確かめる。20 秒ほどで終わる。
#   既定の設定では、64 KB の応答は kernel の送信 buffer に全部入り、write が待たされない。
#   そこで、専用の network namespace の中だけで buffer を 4096 byte に絞る。ホストの設定は変えない。
set -u; cd "$(dirname "$0")/.."; export BIN=$PWD/bazel-bin/httpd/servers/listener/listener
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${1:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_slow_client.sh" inside
fi
ip link set lo up; sysctl -qw net.ipv4.tcp_wmem="4096 4096 4096"
site=$(mktemp -d); mkdir $site/public; head -c 65535 /dev/urandom > $site/public/big
(cd $site; exec $BIN > log) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
sleep 0.5
python3 - "$site/public/big" $pid <<'PY'
import os, socket, sys, threading, time
failed = 0; big = open(sys.argv[1], "rb").read(); before = len(os.listdir(f"/proc/{sys.argv[2]}/fd"))
def check(name, good, value):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value)
def ask(path, small=False):
    s = socket.socket()
    if small: s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2048)
    s.connect(("127.0.0.1", 18081)); s.sendall(f"GET {path} HTTP/1.1\r\nHost: a\r\n\r\n".encode()); return s
def rest(s):
    got = b""
    try:
        while more := s.recv(65536): got += more
    except ConnectionError: pass
    return got
def behind(pace):
    """big を pace どおりに受け取る client の、次に並んだ client が待った秒数"""
    s = ask("/big", small=True); start = time.time(); time.sleep(0.3); waited = []
    def other(): o = ask("/health"); waited.append(b"200 OK" in rest(o) and time.time() - start)
    t = threading.Thread(target=other); t.start(); got = 0
    while t.is_alive() and time.time() - start < 25:
        if pace: got += len(s.recv(pace))
        time.sleep(0.1)
    t.join(); got += len(rest(s)); return waited[0], got
body = rest(ask("/big")).split(b"\r\n\r\n", 1)[1]
check("write が何回にも分かれても、全部そのまま届く", body == big, f"{len(body)} byte")
waited, got = behind(200)
check("少しずつ受け取る client は 10 秒ほどで打ち切る", 8.5 < waited < 15.5 and got < len(big), f"{waited:.1f} 秒、{got} byte")
waited, got = behind(0)
# 1 回目の write が 5 秒待って途中までの長さを返し、2 回目がもう 5 秒待って失敗する
check("まったく受け取らない client は 10 秒ほどで打ち切る", 8.5 < waited < 15.5 and got < len(big), f"{waited:.1f} 秒、{got} byte")
time.sleep(0.2); after = len(os.listdir(f"/proc/{sys.argv[2]}/fd"))
check("fd の数は元のまま", before == after, f"{before} → {after}")
sys.exit(failed)
PY
