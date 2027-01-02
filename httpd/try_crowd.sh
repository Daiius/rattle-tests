#!/usr/bin/env bash
# 何十本もの接続が混み合っても、並行して処理できるかを確かめる。40 秒ほどで終わる。先に ./check.sh httpd でビルドしておく。
#   送信を待たされる場合も試すため、専用の network namespace の中で buffer を 4096 byte に絞る。ホストの設定は変えない。
set -u; cd "$(dirname "$0")/.."; export BIN=$PWD/bazel-bin/httpd/servers/web_file/web_file
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${1:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 90 unshare -rn "$PWD/httpd/try_crowd.sh" inside
fi
ip link set lo up; sysctl -qw net.ipv4.tcp_wmem="4096 4096 4096"
site=$(mktemp -d); mkdir $site/public; : > $site/keys; head -c 65535 /dev/urandom > $site/public/big
(cd $site; exec $BIN > log) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
sleep 0.5
python3 - "$site/public/big" $pid <<'PY'
import os, socket, struct, sys, threading, time
failed = 0; big = open(sys.argv[1], "rb").read(); pid = sys.argv[2]; SLOTS = 32
def fds(): return len(os.listdir(f"/proc/{pid}/fd"))
def cpu(): f = open(f"/proc/{pid}/stat").read().split(); return (int(f[13]) + int(f[14])) / os.sysconf("SC_CLK_TCK")
def check(name, good, value):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value, flush=True)
def connect(small=False):
    s = socket.socket(); s.settimeout(30)
    if small: s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2048)
    s.connect(("127.0.0.1", 18085)); return s
def ask(path, small=False):
    s = connect(small); s.sendall(f"GET {path} HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n".encode()); return s
def rest(s):
    got = b""
    try:
        while more := s.recv(65536): got += more
    except ConnectionError: pass
    return got
def timed(path="/health"):
    start = time.time(); ok = b"200 OK" in rest(ask(path)); return ok, time.time() - start
def many(count, work):
    out = [None] * count
    def one(i): out[i] = work(i)
    threads = [threading.Thread(target=one, args=(i,)) for i in range(count)]
    for t in threads: t.start()
    for t in threads: t.join()
    return out
before = fds()

quiet = [connect() for _ in range(SLOTS - 1)]; time.sleep(0.3)
answers = [timed() for _ in range(50)]
check("黙った接続が 31 本あっても、すぐ応答する", all(ok for ok, _ in answers) and max(t for _, t in answers) < 0.2, f"最長 {max(t for _, t in answers)*1000:.1f} ms")
check("開いている fd は接続の数だけ増える", fds() == before + SLOTS - 1, f"{before} → {fds()}")
quiet.append(connect()); time.sleep(0.3); late = ask("/health"); late.settimeout(1.5)
try: early = late.recv(100)
except TimeoutError: early = b""
check("32 本で埋まると、33 本目は待つ", early == b"" and fds() == before + SLOTS, f"fd {fds()}")
used = cpu(); time.sleep(1); used = cpu() - used
check("埋まっていて次が並んでいても、CPU を使い続けない", used < 0.05, f"1 秒に {used:.2f} 秒")
start = time.time(); quiet.pop().close(); late.settimeout(5); got = rest(late)
check("1 本空くと、33 本目がすぐ応答を受け取る", b"200 OK" in got and time.time() - start < 0.2, f"{(time.time()-start)*1000:.1f} ms")
start = time.time(); answers = [rest(s) for s in quiet]; waited = time.time() - start
check("黙った 31 本は、まとめて時間切れになり、何も送らずに閉じる", all(a == b"" for a in answers) and waited < 12.5, f"{waited:.1f} 秒後まで")
time.sleep(0.2); check("fd の数は元のまま", fds() == before, f"{before} → {fds()}")

def slow_send(i):
    s = connect()
    for byte in b"GET /big HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n": s.sendall(bytes([byte])); time.sleep(0.02)
    return rest(s).split(b"\r\n\r\n", 1)[1] == big
start = time.time(); out = many(30, slow_send)
check("1 byte ずつ送る 30 本が、並行して全部そのまま受け取る", all(out) and time.time() - start < 5, f"{sum(out)} 本、{time.time()-start:.1f} 秒")
def slow_take(i):
    s = ask("/big", small=True); got = b""
    while more := s.recv(2000 + 37 * i): got += more; time.sleep(0.01)
    return got.split(b"\r\n\r\n", 1)[1] == big
start = time.time(); out = []
t = threading.Thread(target=lambda: out.extend(many(30, slow_take))); t.start(); time.sleep(0.3); during = timed()
t.join()
check("ゆっくり受け取る 30 本が、全部そのまま受け取る", len(out) == 30 and all(out), f"{sum(out)} 本、{time.time()-start:.1f} 秒")
check("その間も、ほかの client にはすぐ応答する", during[0] and during[1] < 0.2, f"{during[1]*1000:.1f} ms")
stuck = [ask("/big", small=True) for _ in range(5)]; start = time.time(); time.sleep(0.2); n = fds(); used = cpu()
while fds() > before and time.time() - start < 20: time.sleep(0.1)
waited = time.time() - start; used = cpu() - used
check("受け取らない 5 本は 10 秒ほどで打ち切る", n == before + 5 and 8.5 < waited < 12.5, f"fd {n}、{waited:.1f} 秒後まで")
check("待っている間、CPU を使い続けない", used < 0.1, f"{waited:.0f} 秒で {used:.2f} 秒")
def burst(i): return all(b"200 OK" in rest(ask("/health")) for _ in range(20))
start = time.time(); out = many(100, burst)
check("100 本ずつ 20 回、同時に押し寄せる", all(out) and time.time() - start < 10, f"{sum(out)} 本、{time.time()-start:.1f} 秒")
def reset(i):
    s = ask("/big", small=True); time.sleep(0.01 * (i % 5)); s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0)); s.close()
for _ in range(5): many(40, reset)
time.sleep(0.5); ok, t = timed(); check("途中で RST 200 件のあとも応答する", ok and t < 0.2, f"{t*1000:.1f} ms")
check("最後の fd の数", fds() == before, f"{before} → {fds()}")
sys.exit(failed)
PY
