#!/usr/bin/env bash
# アクセスログを確かめる。15 秒ほどで終わる。先に ./check.sh httpd でビルドしておく。
#   httpd/try_log.sh           epoll と web_file の両方を、並行して
#   httpd/try_log.sh web_file  片方だけ
#   専用の network namespace の中で動かすので、ほかの試験と同時に実行してよい。
set -u; cd "$(dirname "$0")/.."
case "${1:-both}" in
  both) "$0" epoll & "$0" web_file; second=$?; wait $!; exit $(($? | second)) ;;
  epoll) export PORT=18082 ENDS=0 ;;
  web_file) export PORT=18085 ENDS=-15 ;;  # 終わるように頼まれたときの処理は、まだない
  *) echo "epoll か web_file" >&2; exit 2 ;;
esac
export SERVER=$1 BIN=$PWD/bazel-bin/httpd/servers/$1/$1
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${2:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_log.sh" "$1" inside
fi
ip link set lo up
# 送信 buffer を小さくする。大きいままだと、応答が全部 kernel に入り、client が途中で切っても server には分からない
echo '4096 4096 4096' > /proc/sys/net/ipv4/tcp_wmem
site=$(mktemp -d); trap 'rm -r $site' EXIT; mkdir $site/public; head -c 65535 /dev/urandom > $site/public/big; cd $site
python3 - <<'PY'
import os, signal, socket, subprocess, sys, time
failed = 0; PORT, ENDS, SERVER = int(os.environ["PORT"]), int(os.environ["ENDS"]), os.environ["SERVER"]
def check(name, good, value=""):
    global failed; failed |= not good; print("ok " if good else "NG ", SERVER, name, "|", value, flush=True)
def start(out):
    p = subprocess.Popen([os.environ["BIN"]], stdout=out)
    for _ in range(100):
        try: socket.create_connection(("127.0.0.1", PORT)).close(); return p
        except ConnectionRefusedError: time.sleep(0.02)
    sys.exit("起動しない")
def stop(p): p.send_signal(signal.SIGTERM); return p.wait(15)
def talk(data, cut=False):
    s = socket.socket(); s.settimeout(15)
    if cut: s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4096)
    s.connect(("127.0.0.1", PORT)); s.sendall(data); got = b""
    if cut: time.sleep(0.3); s.close(); return b""
    try:
        while more := s.recv(65536): got += more
    except ConnectionError: pass
    return got
end = b"Host: a\r\nConnection: close\r\n\r\n"
cases = [  # 送るもの、ログの行
    ("ふつうの GET", b"GET /health HTTP/1.1\r\n" + end, b"200 GET /health HTTP/1.1"),
    ("query も残る", b"GET /?a=1 HTTP/1.1\r\n" + end, b"200 GET /?a=1 HTTP/1.1"),
    ("% は復号せず、届いたとおりに書く", b"GET /%0d%0a200 HTTP/1.1\r\n" + end, b"404 GET /%0d%0a200 HTTP/1.1"),
    ("file", b"HEAD /big HTTP/1.1\r\n" + end, b"200 HEAD /big HTTP/1.1"),
    ("ヘッダーは残らない", b"GET / HTTP/1.1\r\nCookie: secret\r\n" + end, b"200 GET / HTTP/1.1"),
    ("改行だけ・ESC・日本語は ? になる", b"GET /\n200 \x1b[2J\xe3\x81\x82 HTTP/1.1\r\n" + end, b"400 GET /?200 ?[2J??? HTTP/1.1"),
    ("長い 1 行目は 200 文字まで", b"GET /" + b"a" * 1000 + b" HTTP/1.1\r\n" + end, b"404 GET /" + b"a" * 195),
]
log = open("log", "wb"); p = start(log)
for _, data, _ in cases: talk(data)
talk(b"GET /big HTTP/1.1\r\n" + end, cut=True)   # 応答の途中で切る
s = socket.create_connection(("127.0.0.1", PORT)); s.settimeout(5)
for i in range(3): s.sendall(b"GET /%d HTTP/1.1\r\nHost: a\r\n\r\n" % i); s.recv(4096)
s.close(); late = talk(b"GET /slow"); status = stop(p); lines = open("log", "rb").read().split(b"\n")
for i, (name, _, want) in enumerate(cases): check(name, lines[i] == want, lines[i].decode()[:60])
rest = lines[len(cases):]
check("途中で切られた応答は、残らない", not any(b"/big" in l and l.startswith(b"200 GET") for l in lines))
check("keep-alive の 3 つは、1 行ずつ順番に", rest[:3] == [b"404 GET /%d HTTP/1.1" % i for i in range(3)])
check("時間切れの 408 も残る", late.startswith(b"HTTP/1.1 408") and rest[3] == b"408 GET /slow", rest[3].decode())
check("行の数は、送り終えた応答の数と同じ", len(lines) == len(cases) + 5 and lines[-1] == b"" and status == ENDS, f"{len(lines) - 1} 行")
def answers(out, name, after=lambda: None):
    p = start(out); after(); got = [talk(cases[0][1]) for _ in range(2)]
    check(name, all(g.startswith(b"HTTP/1.1 200") for g in got) and stop(p) == ENDS)
answers(open("/dev/full", "wb"), "ログの書き込みが失敗しても（/dev/full）、応答は返る")
r, w = os.pipe(); answers(w, "ログを読む側が終わっていても（pipe）、応答は返る", lambda: (os.close(r), os.close(w)))
sys.exit(failed)
PY
