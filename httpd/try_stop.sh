#!/usr/bin/env bash
# SIGTERM と SIGINT で、処理中のものを終えてから終わるかを確かめる。20 秒ほどで終わる。先に ./check.sh httpd でビルドしておく。
#   httpd/try_stop.sh           epoll と web_file の両方を、並行して
#   httpd/try_stop.sh web_file  片方だけ
#   専用の network namespace の中で動かすので、ほかの試験と同時に実行してよい。
set -u; cd "$(dirname "$0")/.."
case "${1:-both}" in
  both) "$0" epoll & "$0" web_file; second=$?; wait $!; exit $(($? | second)) ;;
  epoll) export PORT=18082 LATEST=12 ;;
  web_file) export PORT=18085 LATEST=14 ;;  # 408 のあとも、client が閉じるまで 2 秒まで読み捨てる
  *) echo "epoll か web_file" >&2; exit 2 ;;
esac
export SERVER=$1 BIN=$PWD/bazel-bin/httpd/servers/$1/$1
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${2:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_stop.sh" "$1" inside
fi
ip link set lo up; sysctl -qw net.ipv4.tcp_wmem="4096 4096 4096"  # 送信が途中で止まる状態を作る
site=$(mktemp -d); trap 'rm -r $site' EXIT; mkdir $site/public; : > $site/keys; head -c 65535 /dev/urandom > $site/public/big; cd $site
python3 - <<'PY'
import os, signal, socket, subprocess, sys, time
failed = 0; PORT, LATEST, SERVER = int(os.environ["PORT"]), int(os.environ["LATEST"]), os.environ["SERVER"]; big = open("public/big", "rb").read()
def check(name, good, value=""):
    global failed; failed |= not good; print("ok " if good else "NG ", SERVER, name, "|", value, flush=True)
def start():
    p = subprocess.Popen([os.environ["BIN"]], stdout=subprocess.DEVNULL)
    for _ in range(100):
        try: socket.create_connection(("127.0.0.1", PORT)).close(); return p
        except ConnectionRefusedError: time.sleep(0.02)
    sys.exit("起動しない")
def connect(small=False):
    s = socket.socket()
    if small: s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4096)
    s.settimeout(20); s.connect(("127.0.0.1", PORT)); return s
REQUEST = b"GET /health HTTP/1.1\r\nHost: a\r\n\r\n"
def rest(s):
    got = b""
    try:
        while more := s.recv(65536): got += more
    except ConnectionError: got += b"RESET"
    return got
def stops(p, within, begun):
    try: status = p.wait(within)
    except subprocess.TimeoutExpired: p.kill(); status = "終わらない"
    return status, time.time() - begun

for name in ["SIGTERM", "SIGINT"]:
    p = start(); time.sleep(0.2); begun = time.time(); p.send_signal(getattr(signal, name)); status, took = stops(p, 5, begun)
    check(f"{name}: 接続がなければ、すぐに 0 で終わる", status == 0 and took < 0.5, f"status {status}、{took:.2f} 秒")

p = start(); idle = connect(); idle.sendall(REQUEST); idle.recv(1000)
part = connect(); part.sendall(REQUEST[:10]); slow = connect(True); slow.sendall(b"GET /big HTTP/1.1\r\nHost: a\r\n\r\n"); time.sleep(0.3)
begun = time.time(); p.send_signal(signal.SIGTERM)
check("遊んでいる接続は、すぐに閉じる", rest(idle) == b"" and time.time() - begun < 0.5, f"{time.time() - begun:.2f} 秒")
try: connect(); refused = False
except ConnectionRefusedError: refused = True
check("新しい接続は断る", refused)
time.sleep(1.5); check("処理中のものがある間は、終わらない", p.poll() is None)
p.send_signal(signal.SIGTERM); time.sleep(0.1); check("もう一度 SIGTERM を送っても、処理は続く", p.poll() is None)
got = rest(slow); check("送っている途中の file は、最後まで届く", got.split(b"\r\n\r\n", 1)[1] == big, f"{len(got)} byte")
part.sendall(REQUEST[10:]); got = rest(part); check("途中まで届いていたリクエストにも、答えてから閉じる", got.startswith(b"HTTP/1.1 200") and got.endswith(b"ok\n"))
last = time.time(); status, took = stops(p, 5, last); check("全部終わったら、0 で終わる", status == 0 and took < 0.5, f"status {status}、{took:.2f} 秒")

p = start(); stuck = connect(); stuck.sendall(REQUEST[:10]); time.sleep(0.3); begun = time.time(); p.send_signal(signal.SIGTERM)
got = rest(stuck); status, took = stops(p, 5, begun)
check("黙ったままの client がいても、時間切れ（10 秒）で終わる", got.startswith(b"HTTP/1.1 408") and status == 0 and 8 < took < LATEST, f"status {status}、{took:.1f} 秒")

p = start(); full = [connect() for _ in range(32)]
for s in full: s.sendall(REQUEST[:10])
time.sleep(0.3); queued = connect(); queued.sendall(REQUEST); time.sleep(0.2); p.send_signal(signal.SIGTERM)
check("まだ受け付けていない接続は、応答せずに切る", rest(queued) in (b"", b"RESET"))
for s in full: s.sendall(REQUEST[10:])
check("受け付けてあった 32 本には、全部答える", all(rest(s).endswith(b"ok\n") for s in full)); check("そして 0 で終わる", stops(p, 5, time.time())[0] == 0)
sys.exit(failed)
PY
