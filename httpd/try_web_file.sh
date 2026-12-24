#!/usr/bin/env bash
# servers/web_file が、何本もの接続を並行して進めるかを確かめる。15 秒ほどで終わる。
#   write が待たされる場合も通すため、専用の network namespace の中だけで送信 buffer を絞る。ホストの設定は変えない。
set -u; cd "$(dirname "$0")/.."; export BIN=$PWD/bazel-bin/httpd/servers/web_file/web_file
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${1:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_web_file.sh" inside
fi
ip link set lo up; sysctl -qw net.ipv4.tcp_wmem="4096 4096 4096"
site=$(mktemp -d); mkdir $site/public; head -c 65535 /dev/urandom > $site/public/big; echo hello > $site/public/small
(cd $site; exec $BIN) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
sleep 0.5
python3 - "$site/public/big" $pid <<'PY'
import os, socket, sys, time
failed = 0; big = open(sys.argv[1], "rb").read(); pid = sys.argv[2]
def fds(): return len(os.listdir(f"/proc/{pid}/fd"))
def ticks(): return sum(map(int, open(f"/proc/{pid}/stat").read().rsplit(")", 1)[1].split()[11:13]))
before = fds()
def check(name, good, value=""):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value)
def connect(small=False):
    s = socket.socket(); s.settimeout(10)
    if small: s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2048)
    s.connect(("127.0.0.1", 18085)); return s
def request(path): return f"GET {path} HTTP/1.1\r\nHost: a\r\n\r\n".encode()
def rest(s):
    got = b""
    while more := s.recv(65536): got += more
    s.close(); return got
def ask(path):
    start = time.time(); s = connect(); s.sendall(request(path)); return rest(s), time.time() - start
body = lambda answer: answer.split(b"\r\n\r\n", 1)[1]

got, _ = ask("/small"); check("file を返す", got.startswith(b"HTTP/1.1 200") and body(got) == b"hello\n")
got, _ = ask("/nothing"); check("ない file は 404", got.startswith(b"HTTP/1.1 404"))
silent = [connect() for _ in range(20)]
got, took = ask("/small"); check("黙った接続が 20 本あっても、すぐ応答する", body(got) == b"hello\n" and took < 0.5, f"{took:.3f} 秒")
slow = connect(small=True); slow.sendall(request("/big")); time.sleep(0.3)
got, took = ask("/small"); check("受け取らない client がいても、すぐ応答する", body(got) == b"hello\n" and took < 0.5, f"{took:.3f} 秒")
got = rest(slow); check("待たされた write の続きから送り、全部そのまま届く", body(got) == big, f"{len(body(got))} byte")
halves = [connect() for _ in range(10)]
for s in halves: s.sendall(request("/small")[:9])
time.sleep(0.1)
for s in reversed(halves): s.sendall(request("/small")[9:])
check("分かれて届くリクエストを、混ざらずに読む", all(body(rest(s)) == b"hello\n" for s in halves))
more = [connect() for _ in range(12)]; late = connect(); late.sendall(request("/small")); time.sleep(0.3)
late.settimeout(0.5)
try: late.recv(1); waits = False
except TimeoutError: waits = True
check("32 本が埋まっている間、33 本目は待つ", waits)
used = ticks(); time.sleep(1.5); used = ticks() - used
check("待っている間、CPU を使わない", used <= 3, f"1.5 秒で {used} tick")
silent.pop().close(); late.settimeout(5); check("1 本空くと、33 本目に応答する", body(rest(late)) == b"hello\n")
for s in silent + more: s.close()
time.sleep(1.3); after = fds(); check("fd の数は元のまま", before == after, f"{before} → {after}")
sys.exit(failed)
PY
