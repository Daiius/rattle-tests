#!/usr/bin/env bash
# `web_file` の note の API（/notes）を確かめる。数秒で終わる。先に ./check.sh httpd でビルドしておく。
#   専用の network namespace の中で動かすので、ほかの試験と同時に実行してよい。
set -u; cd "$(dirname "$0")/.."
export BIN=$PWD/bazel-bin/httpd/servers/web_file/web_file
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${1:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_notes.sh" inside
fi
ip link set lo up
site=$(mktemp -d); mkdir $site/public; printf '1 %s\n2 %s\n' 0123456789abcdef0123456789abcdef fedcba9876543210fedcba9876543210 > $site/keys; echo 'secret file' > $site/public/notes; echo 'page' > $site/public/a.txt
(cd $site; exec $BIN > log) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
sleep 0.5
python3 - $site/log <<'PY'
import socket, sys, time
failed = 0; ANN, BOB = b"0123456789abcdef0123456789abcdef", b"fedcba9876543210fedcba9876543210"
def check(name, good, value=""):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value, flush=True)
class Client:
    def __init__(self):
        self.s = socket.create_connection(("127.0.0.1", 18085)); self.s.settimeout(20); self.s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); self.got = b""
    def send(self, token, method, path, body=None, more=b"", pieces=1):
        raw = method + b" " + path + b" HTTP/1.1\r\nHost: a\r\n" + more
        if token is not None: raw += b"Authorization: Bearer " + token + b"\r\n"
        if body is not None: raw += b"Content-Length: %d\r\n" % len(body)
        raw += b"\r\n" + (body or b""); self.head_only = method == b"HEAD"
        for i in range(pieces): self.s.sendall(raw[len(raw) * i // pieces:len(raw) * (i + 1) // pieces]); pieces > 1 and time.sleep(0.02)
    def answer(self):
        while b"\r\n\r\n" not in self.got:
            more = self.s.recv(65536)
            if not more: return None, b"", b""
            self.got += more
        head, self.got = self.got.split(b"\r\n\r\n", 1)
        size = 0 if self.head_only else int([l for l in head.split(b"\r\n") if l.lower().startswith(b"content-length:")][0].split(b":")[1])
        while len(self.got) < size: self.got += self.s.recv(65536)
        body, self.got = self.got[:size], self.got[size:]
        return int(head.split()[1]), head, body
    def ask(self, *a, **k): self.send(*a, **k); return self.answer()
def block(*all): return b"".join(b"%d\n%s\n" % (len(w), w) for w in all)
a, b = Client(), Client()
check("はじめは空", a.ask(ANN, b"GET", b"/notes")[::2] == (200, b""))
status, head, body = a.ask(ANN, b"POST", b"/notes", b"ann 1\n2\nx")
check("追加（ann）", status == 201 and b"Location: /notes/0\r\n" in head and b"\r\nDate: " in head, head.split(b"\r\n")[0])
check("追加（bob。番号は本人の中で数える）", b.ask(BOB, b"POST", b"/notes", b"bob secret")[::2] == (201, b"0\r\n"))
check("追加（ann、少しずつ届く）", a.ask(ANN, b"POST", b"/notes", b"second", pieces=12)[::2] == (201, b"1\r\n"))
check("一覧は自分の note だけ（ann）", a.ask(ANN, b"GET", b"/notes")[2] == block(b"ann 1\n2\nx", b"second"))
check("一覧は自分の note だけ（bob）", b.ask(BOB, b"GET", b"/notes")[2] == block(b"bob secret"))
check("同じ接続でも、送り主はリクエストごとに決まる", a.ask(BOB, b"GET", b"/notes")[2] == block(b"bob secret"))
check("1 件", a.ask(ANN, b"GET", b"/notes/1")[::2] == (200, b"second"))
check("ほかの人の番号は 404", b.ask(BOB, b"GET", b"/notes/1")[0] == 404)
status, head, body = a.ask(ANN, b"HEAD", b"/notes/1")
check("HEAD には本文がない", status == 200 and b"Content-Length: 6" in head and a.got == b"")
seen = set()
for token in (None, b"", ANN[:-1], ANN + b"2", ANN.upper()):
    for method, path, body in ((b"GET", b"/notes", None), (b"GET", b"/notes/0", None), (b"POST", b"/notes", b"x"), (b"DELETE", b"/notes", None), (b"GET", b"/notes/9", None)):
        status, head, body = Client().ask(token, method, path, body)
        seen.add((status, b"\r\n".join(l for l in head.split(b"\r\n") if not l.startswith(b"Date:")), body))
check("token がない・違う 25 通りは、どれも同じ 401", len(seen) == 1 and next(iter(seen))[0] == 401, len(seen))
check("断られた追加は残らない", a.ask(ANN, b"GET", b"/notes")[2] == block(b"ann 1\n2\nx", b"second"))
check("Authorization が 2 つなら 401", Client().ask(ANN, b"GET", b"/notes", more=b"Authorization: Bearer " + BOB + b"\r\n")[0] == 401)
check("%6e で書いても同じ場所", a.ask(ANN, b"GET", b"/%6eotes/1")[::2] == (200, b"second"))
check("public/notes という file は返さない", b"secret file" not in a.ask(ANN, b"GET", b"/notes")[2] and a.ask(None, b"GET", b"/notes")[0] == 401)
check("file はこれまでどおり、token なしで", a.ask(None, b"GET", b"/a.txt")[::2] == (200, b"page\n"))
check("使えないメソッド", a.ask(ANN, b"DELETE", b"/notes")[0] == 405)
check("chunked は 411", a.ask(None, b"POST", b"/notes", more=b"Authorization: Bearer " + ANN + b"\r\nTransfer-Encoding: chunked\r\n\r\n2\r\nhi\r\n0\r\n")[0] == 411)
c = Client(); big = bytes(range(256)) * 8
check("2048 byte ちょうどは入り、そのまま返る", c.ask(BOB, b"POST", b"/notes", big)[::2] == (201, b"1\r\n") and c.ask(BOB, b"GET", b"/notes/1")[2] == big)
check("2049 byte は 413", c.ask(BOB, b"POST", b"/notes", big + b"x")[0] == 413)
for _ in range(98):
    if b"Connection: close" in c.ask(BOB, b"POST", b"/notes", big)[1]: c = Client()  # 1 本の接続で答えるのは 100 個まで
c = Client()
check("101 個目は 409", c.ask(BOB, b"POST", b"/notes", b"x")[0] == 409)
check("ann には影響しない", a.ask(ANN, b"POST", b"/notes", b"third")[::2] == (201, b"2\r\n"))
d = Client(); want = block(b"bob secret", *[big] * 99); d.send(BOB, b"GET", b"/notes"); c.send(ANN, b"GET", b"/notes")
check("bob の大きな一覧と同時に、ann にも自分の note だけ", c.answer()[2] == block(b"ann 1\n2\nx", b"second", b"third"))
check("大きな一覧も全部届く", d.answer()[2] == want, len(want))
log = open(sys.argv[1], "rb").read()
check("ログに token と note の中身は出ない", ANN not in log and BOB not in log and b"secret" not in log and b"201 POST /notes" in log)
sys.exit(failed)
PY
