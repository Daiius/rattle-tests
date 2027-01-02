#!/usr/bin/env bash
# 同じ接続で続けてリクエストを受けられるかを確かめる。20 秒ほどで終わる。先に ./check.sh httpd でビルドしておく。
#   ./try_keepalive.sh            epoll 版        ./try_keepalive.sh web_file   web_file 版
#   専用の network namespace の中で動かすので、ほかの試験と同時に実行してよい。
set -u; cd "$(dirname "$0")/.."; server=${1:-epoll}
case $server in epoll) export PORT=18082 ;; web_file) export PORT=18085 ;; *) echo "epoll か web_file" >&2; exit 2 ;; esac
export BIN=$PWD/bazel-bin/httpd/servers/$server/$server
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${2:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_keepalive.sh" "$server" inside
fi
ip link set lo up
site=$(mktemp -d); mkdir $site/public; : > $site/keys; head -c 65535 /dev/urandom > $site/public/big; echo 'a {}' > $site/public/a.css
(cd $site; exec $BIN > log) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
sleep 0.5
python3 - "$site/public/big" $pid <<'PY'
import os, socket, sys, time
failed = 0; big = open(sys.argv[1], "rb").read(); pid = sys.argv[2]
def fds(): return len(os.listdir(f"/proc/{pid}/fd"))
def check(name, good, value=""):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value, flush=True)
def connect():
    s = socket.create_connection(("127.0.0.1", int(os.environ["PORT"]))); s.settimeout(20); s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); return s
def ask(s, path="/health", more="", method="GET", body=b""):
    s.sendall(f"{method} {path} HTTP/1.1\r\nHost: a\r\n{more}\r\n".encode() + body)
left = {}
# 応答を 1 つ分だけ読む。続きがあれば left に残る
def answer(s, with_body=True):
    got = left.pop(s, b"")
    while b"\r\n\r\n" not in got:
        more = s.recv(65536)
        if not more: return None
        got += more
    head, body = got.split(b"\r\n\r\n", 1)
    size = int(next(l for l in head.split(b"\r\n") if l.lower().startswith(b"content-length:")).split(b":")[1]) if with_body else 0
    while len(body) < size: body += s.recv(65536)
    if body[size:]: left[s] = body[size:]
    return head.split(b"\r\n")[0].split(b" ", 1)[1].decode(), b"\r\nConnection: close" in head, body[:size]
def ended(s, within=2):
    s.settimeout(within)
    try: return left.get(s, b"") == b"" and s.recv(100) == b""
    except (TimeoutError, ConnectionError): return False
before = fds()

s = connect(); out = []
for path in ["/health", "/a.css", "/nothing", "/", "/big"]: ask(s, path); out.append(answer(s))
check("1 本の接続で 5 つ続けて答える", [o[0] for o in out] == ["200 OK", "200 OK", "404 Not Found", "200 OK", "200 OK"] and not any(o[1] for o in out), [o[0] for o in out])
check("中身も正しい", out[0][2] == b"ok\n" and out[1][2] == b"a {}\n" and out[4][2] == big)
ask(s, "/big", method="HEAD"); head = answer(s, False); ask(s); check("HEAD の次の応答も正しい", head[0] == "200 OK" and answer(s)[2] == b"ok\n")
ask(s, "/", "Content-Length: 5\r\n", "POST", b"hello"); no = answer(s); ask(s)
check("本文付きの POST の次の応答も正しい", no[0] == "405 Method Not Allowed" and answer(s)[2] == b"ok\n")
CHUNKED = "Transfer-Encoding: chunked\r\n"; parts = b"5;a=b\r\nhello\r\n0\r\nX: y\r\n\r\n"
ask(s, "/", CHUNKED, "POST", parts); no = answer(s); ask(s)
check("chunked の POST の次の応答も正しい", no[0] == "405 Method Not Allowed" and not no[1] and answer(s)[2] == b"ok\n")
ask(s, "/", CHUNKED, "POST")
for byte in parts: s.sendall(bytes([byte])); time.sleep(0.005)
no = answer(s); ask(s); check("chunked の本文が 1 byte ずつ届いても、次の応答も正しい", no[0] == "405 Method Not Allowed" and not no[1] and answer(s)[2] == b"ok\n")
ask(s, "http://localhost/a.css"); check("host も書いた request target", answer(s)[2] == b"a {}\n")
ask(s, more="If-None-Match: *\r\n"); a = answer(s, False); ask(s, more='If-Match: "x"\r\n'); b = answer(s)
check("/health にも条件が効く", (a[0], b[0]) == ("304 Not Modified", "412 Precondition Failed") and not a[1] and not b[1], (a[0], b[0]))
ask(s, more="Connection: keep-alive\r\n"); check("Connection: keep-alive", not answer(s)[1])
ask(s, more="connection: Close\r\n"); check("Connection: close なら、伝えてから閉じる", answer(s)[1] and ended(s))
s = connect(); ask(s, more="Connection: upgrade\r\n"); check("知らない Connection の値なら閉じる", answer(s)[1] and ended(s))
s = connect(); s.sendall(b"nonsense\r\n\r\n"); bad = answer(s); check("不正なリクエストのあとは閉じる", bad[0] == "400 Bad Request" and bad[1] and ended(s))

s = connect(); start = time.time(); ask(s, "/", "Content-Length: 5\r\nExpect: 100-continue\r\n", "POST"); no = answer(s)
check("返事を待つ client には、本文を待たずに答えて閉じる", no[0] == "405 Method Not Allowed" and no[1] and ended(s) and time.time() - start < 1)
s = connect(); ask(s, "/", CHUNKED + "Content-Length: 5\r\n", "POST", parts); no = answer(s); check("長さの決め方が 2 つあれば 400", no[0] == "400 Bad Request" and ended(s))
s = connect(); s.sendall(b"GET /" + b"a" * 4091); no = answer(s); check("1 行目が終わらないまま上限に届くと 414", no[0] == "414 URI Too Long" and no[1], no[0])
s = connect(); s.sendall(b"GET /health HTTP/1.1\r\nHost: a\r\n\r\n" * 2); one = answer(s)
check("まとめて 2 つ届いたら、1 つだけ答えて閉じる", one[0] == "200 OK" and one[1] and ended(s))
s = connect(); ask(s, "/", "Content-Length: 5\r\n", "POST", b"helloGET /big HTTP/1.1\r\nHost: a\r\n\r\n"); one = answer(s)
check("本文の後ろに続きがあっても、答えるのは 1 つ", one[0] == "405 Method Not Allowed" and one[1] and ended(s))

s = connect(); out = []
for _ in range(100): ask(s); out.append(answer(s))
check("100 個目で閉じると伝えて閉じる", all(o and o[2] == b"ok\n" for o in out) and [o[1] for o in out] == [False] * 99 + [True] and ended(s))
def whole(count, keep):
    start = time.time(); s = None
    for i in range(count):
        if s is None or not keep or i % 99 == 0: s = connect()
        ask(s); answer(s)
    return (time.time() - start) / count * 1e6
check("1 リクエストあたりの時間", True, f"つなぎ直すと {whole(2000, False):.0f} μs、続けると {whole(2000, True):.0f} μs")
del s; time.sleep(0.2); check("fd の数は元のまま", fds() == before, f"{before} → {fds()}")

# 32 本が、次のリクエストを待って遊んでいる。そこへ新しい client が来る。
idle = [connect() for _ in range(32)]
for s in idle: ask(s); answer(s)
time.sleep(1.2); full = fds()
check("32 本で埋まっても、誰も待っていなければ閉じない", full - before == 32, f"残り {full - before} 本")
start = time.time(); new = connect(); ask(new, more="Connection: close\r\n"); got = answer(new); waited = time.time() - start
check("遊んでいる 32 本があっても、新しい client に答える", got[0] == "200 OK" and waited < 1.2, f"{waited:.2f} 秒")
# web_file 版は、client が閉じるのを 2 秒まで待つので、先に閉じてから数える
new.close(); time.sleep(0.1); kept = fds() - before; check("閉じたのは 1 本だけ", kept == 31, f"残り {kept} 本")
for s in idle: s.close()
time.sleep(0.2)
# 応答の途中や、リクエストの途中の接続は、譲らない
busy = [connect() for _ in range(31)]
for s in busy: ask(s); answer(s); s.sendall(b"GET /hea")
busy.append(connect()); busy[-1].sendall(b"GET /hea")
time.sleep(1.2); late = connect(); ask(late, more="Connection: close\r\n"); late.settimeout(2)
try: early = late.recv(100)
except TimeoutError: early = b""
for s in busy: s.sendall(b"lth HTTP/1.1\r\nHost: a\r\n\r\n")
check("リクエストの途中の 32 本は閉じない", early == b"" and all(answer(s)[2] == b"ok\n" for s in busy))
late.settimeout(5); check("その 32 本が遊び始めたら、待っていた client に答える", (answer(late) or [""])[0] == "200 OK")
for s in busy: s.close()
late.close(); time.sleep(0.2)

head = connect(); head.sendall(b"HEAD /he"); idle = connect(); ask(idle); answer(idle); part = connect(); ask(part); answer(part); part.sendall(b"GET /"); start = time.time()
check("遊んだまま 10 秒たつと、何も送らずに閉じる", ended(idle, 15) and 8.5 < time.time() - start < 12.5, f"{time.time() - start:.1f} 秒")
got = answer(part); check("リクエストの途中で 10 秒たつと 408", got[0].startswith("408") and got[1] and ended(part), got[0])
got = answer(head, False); check("HEAD の途中なら、408 に本文を付けない", got[0].startswith("408") and got[2] == b"" and head not in left and ended(head), got[0])
head.close(); idle.close(); part.close(); time.sleep(0.2); check("最後の fd の数", fds() == before, f"{before} → {fds()}")
sys.exit(failed)
PY
