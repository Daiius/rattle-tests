#!/usr/bin/env bash
# `web_file` の login・logout（/session）と、cookie での note の読み書きを確かめる。数秒で終わる。先に ./check.sh httpd でビルドしておく。
#   専用の network namespace の中で動かすので、ほかの試験と同時に実行してよい。最後に /dev/random を短い file に差し替えるが、この中からしか見えない。
set -u; cd "$(dirname "$0")/.."
export BIN=$PWD/bazel-bin/httpd/servers/web_file/web_file
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${1:-}" != inside ]; then
  unshare -rnm true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rnm "$PWD/httpd/try_session.sh" inside
fi
ip link set lo up
site=$(mktemp -d); mkdir $site/public; printf '1 %s\n2 %s\n' 0123456789abcdef0123456789abcdef fedcba9876543210fedcba9876543210 > $site/keys; echo 'secret file' > $site/public/session
start() { (cd $site; exec $BIN >> log) & pid=$!; sleep 0.5; }
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
cat > $site/client.py <<'PY'
import re, socket, sys
failed = 0; ANN, BOB = b"0123456789abcdef0123456789abcdef", b"fedcba9876543210fedcba9876543210"
HERE = b"Sec-Fetch-Site: same-origin\r\n"; NAME = b"__Host-session="
def check(name, good, value=""):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value, flush=True)
def raw(method, path, more=b"", body=None):
    return method + b" " + path + b" HTTP/1.1\r\nHost: a\r\n" + more + (b"Content-Length: %d\r\n" % len(body) if body is not None else b"") + b"\r\n" + (body or b"")
def read(s, head_only=False, got=b""):
    while b"\r\n\r\n" not in got:
        more = s.recv(65536)
        if not more: return None, b"", b"", b""
        got += more
    head, got = got.split(b"\r\n\r\n", 1)
    size = 0 if head_only else int(re.search(rb"(?i)content-length: (\d+)", head)[1])
    while len(got) < size: got += s.recv(65536)
    return int(head.split()[1]), head, got[:size], got[size:]
def ask(method, path, more=b"", body=None):
    s = socket.create_connection(("127.0.0.1", 18085)); s.settimeout(20); s.sendall(raw(method, path, more, body))
    return read(s, method == b"HEAD")[:3]
def bearer(token): return b"Authorization: Bearer " + token + b"\r\n"
def cookie(value): return b"Cookie: " + NAME + value + b"\r\n"
def undated(answer): return answer[0], re.sub(rb"Date: [^\r]*\r\n", b"", answer[1]), answer[2]
def login(token):
    status, head, body = ask(b"POST", b"/session", bearer(token))
    it = re.search(rb"\r\nSet-Cookie: __Host-session=([0-9a-f]{64}); Path=/; Secure; HttpOnly; SameSite=Strict\r\n", head + b"\r\n")
    return it and status == 200 and it[1]
def notes(value, more=b""): return ask(b"GET", b"/notes", cookie(value) + more)
def block(*all): return b"".join(b"%d\n%s\n" % (len(w), w) for w in all)
PY
start
python3 - $site <<'PY'
import sys; sys.path.insert(0, sys.argv[1])
from client import *
import client
NOBODY = undated(ask(b"GET", b"/notes"))
check("名乗らなければ 401", NOBODY[0] == 401)
status, head, body = ask(b"POST", b"/session", bearer(ANN))
check("login の応答。値は Set-Cookie にだけある", status == 200 and head.count(b"Set-Cookie") == 1 and b"Cache-Control: no-store" in head and b"\r\nDate: " in head and body == b"logged in\r\n", head.split(b"\r\n")[0])
ann, ann2, bob = login(ANN), login(ANN), login(BOB)
check("login できる", ann and ann2 and bob)
many = [login(BOB) for _ in range(40)]; bob = many[-1]
check("値は毎回違い、半分だけ同じものもない", len({v[:32] for v in many} | {v[32:] for v in many}) == 80)
check("token で追加（ann と bob）", ask(b"POST", b"/notes", bearer(ANN), b"ann 1")[0] == 201 and ask(b"POST", b"/notes", bearer(BOB), b"bob secret")[0] == 201)
check("cookie で自分の note が読める", notes(ann)[::2] == (200, block(b"ann 1")) and notes(ann2)[::2] == (200, block(b"ann 1")) and notes(bob)[::2] == (200, block(b"bob secret")))
check("ほかの cookie と並んでいてもよい", ask(b"GET", b"/notes", b"Cookie: a=1; " + NAME + ann + b"; b=2\r\n")[0] == 200)
check("ほかの人の番号は 404", ask(b"POST", b"/notes", bearer(ANN), b"ann 2")[0] == 201 and ask(b"GET", b"/notes/1", cookie(bob))[0] == 404 and ask(b"GET", b"/notes/1", cookie(ann))[2] == b"ann 2")
check("cookie で追加できる（自分の site のページから）", ask(b"POST", b"/notes", cookie(ann) + HERE, b"from page")[::2] == (201, b"2\r\n"))
bad = [b"", b"Sec-Fetch-Site: cross-site\r\n", b"Sec-Fetch-Site: same-site\r\n", b"Sec-Fetch-Site: none\r\n", HERE + HERE, HERE + b"Sec-Fetch-Site: cross-site\r\n"]
check("ほかの site からの追加は、どれも同じ 401", all(undated(ask(b"POST", b"/notes", cookie(ann) + more, b"forged")) == NOBODY for more in bad))
check("断られた追加は残らない", notes(ann)[2] == block(b"ann 1", b"ann 2", b"from page"))
wrong = [cookie(ann[:-1]), cookie(ann + b"0"), cookie(ann.upper()), cookie(b""), cookie(b"0" * 64), cookie(ANN), bearer(ann), cookie(ann) + cookie(ann), b"Cookie: " + NAME + ann + b"; " + NAME + ann + b"\r\n",
         cookie(ann) + bearer(ANN), cookie(ann) + bearer(BOB), b"Cookie: __host-session=" + ann + b"\r\n", b"Cookie: session=" + ann + b"\r\n"]
check("違う値、取り違え、2 つの cookie、cookie と token の両方は、どれも同じ 401", all(undated(ask(b"GET", b"/notes", more)) == NOBODY for more in wrong), len(wrong))
check("login は token でだけできる", all(undated(ask(b"POST", b"/session", more)) == NOBODY for more in (b"", bearer(b"x"), cookie(ann) + HERE, cookie(ann) + bearer(ANN), bearer(ann))))
check("ほかの site からの logout は 401 で、session は残る", all(undated(ask(b"DELETE", b"/session", cookie(ann) + more)) == NOBODY for more in bad) and notes(ann)[0] == 200)
done = ask(b"DELETE", b"/session", cookie(ann) + HERE)
check("logout。cookie も捨てさせる", done[0] == 200 and b"\r\nSet-Cookie: __Host-session=; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=0\r\n" in done[1])
check("終わった session は 401。その人の別の session と、ほかの人の session は残る", undated(notes(ann)) == NOBODY and notes(ann2)[0] == 200 and notes(bob)[0] == 200)
check("終わった値でも、知らない値でも、logout の答えは同じ", undated(ask(b"DELETE", b"/session", cookie(ann) + HERE)) == undated(done) == undated(ask(b"DELETE", b"/session", cookie(b"0" * 64) + HERE)))
check("token では logout できない", undated(ask(b"DELETE", b"/session", bearer(ANN) + HERE)) == NOBODY)
newer = [login(ANN) for _ in range(7)]
check("8 個までは全部使える", all(notes(v)[0] == 200 for v in [ann2] + newer))
ninth = login(ANN)
check("9 個目で、一番古いものだけが終わる", undated(notes(ann2)) == NOBODY and all(notes(v)[0] == 200 for v in newer + [ninth]) and notes(bob)[0] == 200)
s = socket.create_connection(("127.0.0.1", 18085)); s.settimeout(20); s.sendall(raw(b"POST", b"/session", bearer(ANN))); _, head, _, got = read(s)
value = re.search(rb"session=([0-9a-f]{64})", head)[1]; s.sendall(raw(b"GET", b"/notes", cookie(value))); one = read(s, got=got); s.sendall(raw(b"GET", b"/notes")); two = read(s, got=one[3])
check("受け取った値は、同じ接続の次のリクエストですぐ使える。その次が名乗らなければ 401", one[0] == 200 and two[0] == 401)
check("使えないメソッドは 405", ask(b"GET", b"/session", cookie(bob))[0] == 405 and b"Allow: POST, DELETE\r\n" in ask(b"GET", b"/session")[1] and ask(b"HEAD", b"/session")[2] == b"")
check("%73 で書いても同じ場所で、public/session という file は返さない", login(ANN) and ask(b"POST", b"/%73ession", bearer(ANN))[0] == 200 and b"secret file" not in ask(b"GET", b"/%73ession")[2])
log = open(sys.argv[1] + "/log", "rb").read(); values = [ann, ann2, bob, ninth, value] + many + newer
check("ログに token と session の値は出ない", ANN not in log and BOB not in log and not any(v[:16] in log for v in values) and b"200 POST /session HTTP/1.1\n" in log and b"200 DELETE /session HTTP/1.1\n" in log)
sys.exit(client.failed)
PY
failed=$?
kill $pid; wait $pid 2>/dev/null; head -c 31 /dev/urandom > $site/short; mount --bind $site/short /dev/random || { echo "NG  /dev/random を差し替えられない"; exit 1; }
start
python3 - $site <<'PY' || failed=1
import sys; sys.path.insert(0, sys.argv[1])
from client import *
import client
status, head, body = ask(b"POST", b"/session", bearer(ANN))
check("乱数が 31 byte しか読めなければ 503 で、値を渡さない", status == 503 and b"Set-Cookie" not in head, status)
check("token では、そのまま使える", ask(b"GET", b"/notes", bearer(ANN))[0] == 200)
sys.exit(client.failed)
PY
exit $failed
