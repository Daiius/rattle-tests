#!/usr/bin/env bash
# servers/web_file が、何本もの接続を並行して進め、時間切れで閉じるかを確かめる。25 秒ほどで終わる。
#   write が待たされる場合も通すため、専用の network namespace の中だけで送信 buffer を絞る。ホストの設定は変えない。
set -u; cd "$(dirname "$0")/.."; export BIN=$PWD/bazel-bin/httpd/servers/web_file/web_file
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${1:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_web_file.sh" inside
fi
ip link set lo up; sysctl -qw net.ipv4.tcp_wmem="4096 4096 4096"
site=$(mktemp -d); mkdir $site/public; : > $site/keys; head -c 65535 /dev/urandom > $site/public/big; echo hello > $site/public/small
(cd $site; exec $BIN) & pid=$!
trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -r $site' EXIT
sleep 0.5
python3 - "$site/public/big" $pid <<'PY'
import calendar, email.utils, os, select, socket, sys, time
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
def request(path): return f"GET {path} HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n".encode()
def rest(s):
    got = b""
    while more := s.recv(65536): got += more
    s.close(); return got
def ask(path):
    start = time.time(); s = connect(); s.sendall(request(path)); return rest(s), time.time() - start
body = lambda answer: answer.split(b"\r\n\r\n", 1)[1]

got, _ = ask("/small"); check("file を返す", got.startswith(b"HTTP/1.1 200") and body(got) == b"hello\n")
got, _ = ask("/nothing"); check("ない file は 404", got.startswith(b"HTTP/1.1 404"))

# 印（ETag）。同じ印を持っている client には、中身を送らない
def condition(tag, path="/small", method="GET"):
    s = connect(); s.sendall(f"{method} {path} HTTP/1.1\r\nHost: a\r\nConnection: close\r\nIf-None-Match: {tag}\r\n\r\n".encode()); return rest(s)
def tag_in(answer): return next((line[6:].decode() for line in answer.split(b"\r\n") if line.startswith(b"ETag: ")), None)
small = os.path.join(os.path.dirname(sys.argv[1]), "small"); it = os.stat(small)
got, _ = ask("/small"); tag = tag_in(got)
wanted = f'"{it.st_size:016x}{it.st_mtime_ns // 10**9:016x}{it.st_mtime_ns % 10**9:016x}"'
check("印は、大きさと更新時刻", tag == wanted, tag)
same = lambda got: got.startswith(b"HTTP/1.1 304 Not Modified\r\n") and body(got) == b"" and tag_in(got) == tag
whole = lambda got: got.startswith(b"HTTP/1.1 200") and body(got) == b"hello\n"
check("同じ印なら 304", same(condition(tag)))
check("W/ 付き、* 、いくつか並んだ中にあっても 304", all(same(condition(it)) for it in ("W/" + tag, "*", f'"x", {tag} , "y"')))
check("違う印なら 200", all(whole(condition(it)) for it in ('"x"', tag[:-1], tag + "x", "")))
got = condition(tag, method="HEAD"); check("HEAD にも 304", same(got))
got = condition('"x"', method="HEAD"); check("違う印の HEAD は、本文のない 200", got.startswith(b"HTTP/1.1 200") and body(got) == b"" and tag_in(got) == tag)
check("引用符の中の * は、印の一部として読む", all(whole(condition(it)) for it in ('"a,*,b"', '"x", *')))
public = os.path.dirname(sys.argv[1]); os.mkdir(public + "/folder"); os.mkfifo(public + "/pipe"); open(public + "/huge", "wb").write(b"x" * 65536)
check("directory と FIFO は 404、大きすぎる file は 500。* を付けても 304 にしない", all(
    condition(it, "/" + name).startswith(b"HTTP/1.1 " + code) for name, code in (("folder", b"404"), ("pipe", b"404"), ("huge", b"500")) for it in ("*", '"x"')))
check("ない file は、* でも 404", condition("*", "/nothing").startswith(b"HTTP/1.1 404"))
s = connect(); s.sendall(f"GET /small HTTP/1.1\r\nHost: a\r\nIf-None-Match: {tag}\r\n\r\n".encode()); first = s.recv(65536)
s.sendall(request("/small")); check("304 のあとも、同じ接続で続けられる", same(first) and whole(rest(s)))
# 日付（Date）。どの応答にも、1 行目のすぐ後ろに、応答したときの時刻を付ける
def dated(got, since):
    second = got.split(b"\r\n")[1].decode()
    if not second.startswith("Date: ") or got.count(b"\r\nDate: ") != 1: return False
    at = calendar.timegm(time.strptime(second[6:], "%a, %d %b %Y %H:%M:%S GMT"))
    return second[6:] == email.utils.formatdate(at, usegmt=True) and int(since) <= at <= time.time()
def answers():
    for path, more in (("/", ""), ("/small", ""), ("/nothing", ""), ("/huge", ""), ("/small", f"If-None-Match: {tag}\r\n"), ("/small", 'If-Match: "x"\r\n'), ("/small", "Range: bytes=1-2\r\n"), ("/small", "Range: bytes=9-\r\n"), ("/small", "Host: b\r\n")):
        s = connect(); s.sendall(f"GET {path} HTTP/1.1\r\nHost: a\r\nConnection: close\r\n{more}\r\n".encode()); yield rest(s)
since = time.time(); every = list(answers())
check("どの応答にも Date がある", all(dated(got, since) for got in every), " ".join(got[9:12].decode() for got in every))

# 更新時刻（Last-Modified）。中身を返す応答（200・206・416）にだけ付け、Date より後にはしない
path = os.path.dirname(sys.argv[1]) + "/small"
def stamps(got): return [[email.utils.parsedate_to_datetime(line.split(": ", 1)[1]).timestamp() for line in got.split(b"\r\n\r\n")[0].decode().split("\r\n") if line.startswith(name)] for name in ("Date: ", "Last-Modified: ")]
def told(more="", method="GET"): s = connect(); s.sendall(f"{method} /small HTTP/1.1\r\nHost: a\r\nConnection: close\r\n{more}\r\n".encode()); return stamps(rest(s))
os.utime(path, (784111777, 784111777.9))
check("200・206・416・HEAD に Last-Modified", all(told(*it)[1] == [784111777] for it in ((), ("Range: bytes=1-2\r\n",), ("Range: bytes=9-\r\n",), ("", "HEAD"))))
check("304・412・404 には付けない", told("If-None-Match: *\r\n")[1] == [] and told('If-Match: "x"\r\n')[1] == [] and stamps(ask("/nothing")[0])[1] == [])

# 日付の条件（If-Modified-Since・If-Unmodified-Since）。印で尋ねるヘッダーがあれば、日付は見ない
BEFORE, EXACT, AFTER = "Sun, 06 Nov 1994 08:49:36 GMT", "Sun, 06 Nov 1994 08:49:37 GMT", "Sun, 06 Nov 1994 08:49:38 GMT"
def status(more, method="GET", path="/small"):
    s = connect(); s.sendall(f"{method} {path} HTTP/1.1\r\nHost: a\r\nConnection: close\r\n".encode() + "".join(it + "\r\n" for it in more).encode() + b"\r\n"); got = rest(s)
    return int(got[9:12]) if got.startswith(b"HTTP/1.1 200") or method == "HEAD" or path != "/small" or body(got) != b"hello\n" else "中身を送った"
now_tag = tag_in(ask("/small")[0]); SINCE, UNTIL = "If-Modified-Since: ", "If-Unmodified-Since: "
def statuses(name, want, *asked): got = [status(*it) for it in asked]; check(name, got == want, " ".join(map(str, got)))
statuses("If-Modified-Since が更新時刻以降なら 304、前なら 200", [304, 304, 200, 304], ([SINCE + EXACT],), ([SINCE + AFTER],), ([SINCE + BEFORE],), ([SINCE + EXACT], "HEAD"))
statuses("If-Unmodified-Since が更新時刻より前なら 412、以降なら 200", [412, 200, 200, 412], ([UNTIL + BEFORE],), ([UNTIL + EXACT],), ([UNTIL + AFTER],), ([UNTIL + BEFORE], "HEAD"))
statuses("古い 2 つの書き方の日付も読む。両端の空白は除く", [304, 304, 304], ([SINCE + "Sunday, 06-Nov-94 08:49:37 GMT"],), ([SINCE + "Sun Nov  6 08:49:37 1994"],), ([SINCE + "\t " + EXACT + " \t"],))
statuses("読めない日付と、2 つ以上あるときは無視する", [200, 200, 200, 200], ([SINCE + "yesterday"],), ([UNTIL + "yesterday"],), ([SINCE + EXACT] * 2,), ([UNTIL + BEFORE] * 2,))
statuses("If-None-Match があれば If-Modified-Since を見ない", [200, 304], ([SINCE + EXACT, 'If-None-Match: "x"'],), ([SINCE + BEFORE, "If-None-Match: " + now_tag],))
statuses("If-Match があれば If-Unmodified-Since を見ない", [200, 412], ([UNTIL + BEFORE, "If-Match: " + now_tag],), ([UNTIL + EXACT, 'If-Match: "x"'],))
statuses("412 が 304 より先。範囲も、条件のあと", [412, 304, 206], ([UNTIL + BEFORE, SINCE + EXACT],), ([SINCE + EXACT, "Range: bytes=1-2"],), ([SINCE + BEFORE, "Range: bytes=1-2"],))
statuses("ない file は、日付があっても 404", [404, 404], ([SINCE + AFTER], "GET", "/nothing"), ([UNTIL + BEFORE], "GET", "/nothing"))
os.utime(path, (time.time() + 86400,) * 2); (date, changed) = told(); check("更新時刻が先なら、Date と同じ", date == changed, f"{date} {changed}")
given = email.utils.formatdate(changed[0], usegmt=True); statuses("その日付を送り返されても、変わっていないとは答えない", [200, 412], ([SINCE + given],), ([UNTIL + given],))
os.utime(path, (-5, -5)); check("1970 年より前なら付けず、中身は返す", stamps(ask("/small")[0])[1] == [] and body(ask("/small")[0]) == b"hello\n")
os.utime(path)
s = connect(); s.sendall(b"GET /small HTTP/1.1\r\nHost: a\r\n\r\n"); first = s.recv(65536); time.sleep(1.1); since = time.time(); s.sendall(request("/small"))
check("同じ接続の次の応答では、時計を読み直す", dated(rest(s), since))
# 範囲（Range）。big の中身と突き合わせる
def part(ranges, path="/big", method="GET", more=""):
    s = connect(); s.sendall(f"{method} {path} HTTP/1.1\r\nHost: a\r\nConnection: close\r\n{''.join(f'Range: {it}' + chr(13) + chr(10) for it in ranges)}{more}\r\n".encode()); return rest(s)
def is_part(got, start, stop):
    return got.startswith(b"HTTP/1.1 206 Partial Content\r\n") and body(got) == big[start:stop] \
        and f"\r\nContent-Range: bytes {start}-{stop - 1}/{len(big)}\r\n".encode() in got and f"\r\nContent-Length: {stop - start}\r\n".encode() in got
is_all = lambda got: got.startswith(b"HTTP/1.1 200") and body(got) == big
end = len(big); big_tag = tag_in(ask("/big")[0])
check("5-9、5-、-5、終わりが file より後ろ", all(is_part(part([it]), *place) for it, place in (
    ("bytes=5-9", (5, 10)), ("bytes=0-0", (0, 1)), ("bytes=5-", (5, end)), ("bytes=-5", (end - 5, end)), (f"bytes={end - 1}-", (end - 1, end)), ("bytes=9-999999", (9, end)), ("bytes=-999999", (0, end)), ("BYTES=5-9", (5, 10)))))
cuts = [0, 1, 1000, 4096, 40000, end]
check("分けて受け取ってつなぐと、元の file に戻る", b"".join(body(part([f"bytes={a}-{b - 1}"])) for a, b in zip(cuts, cuts[1:])) == big)
check("file の外は 416", all((got := part([it])).startswith(b"HTTP/1.1 416") and body(got) == b"" and f"\r\nContent-Range: bytes */{end}\r\n".encode() in got for it in (f"bytes={end}-", f"bytes={end}-{end + 5}", "bytes=-0")))
check("読めない範囲、複数の範囲、2 つの Range は無視して全体を返す", all(is_all(part(it)) for it in (
    ["bytes=9-5"], ["bytes=-"], ["bytes="], ["bytes=a-b"], ["bytes=1-2,5-6"], ["lines=1-2"], ["bytes 1-2"], ["bytes=1-2", "bytes=1-2"], ["bytes=" + "9" * 30 + "-"])))
check("If-Range が今の印なら 206、違えば全体", is_part(part(["bytes=5-9"], more=f"If-Range: {big_tag}\r\n"), 5, 10) and all(
    is_all(part(["bytes=5-9"], more=f"If-Range: {it}\r\n")) for it in ('"x"', "W/" + big_tag, "Sat, 26 Dec 2026 00:00:00 GMT")))
check("If-None-Match が先で、合えば 304", part(["bytes=5-9"], more=f"If-None-Match: {big_tag}\r\n").startswith(b"HTTP/1.1 304"))
is_412 = lambda got: got.startswith(b"HTTP/1.1 412") and body(got) == b"" and tag_in(got) == big_tag
check("If-Match が違えば 412、合えば続ける", all(is_412(part(["bytes=5-9"], more=f"If-Match: {it}\r\n")) for it in ('"x"', "W/" + big_tag, '"x", "y"')) and all(
    is_part(part(["bytes=5-9"], more=f"If-Match: {it}\r\n"), 5, 10) for it in (big_tag, "*", '"x", ' + big_tag, f'"x"\r\nIf-Match: {big_tag}')))
check("If-Match が If-None-Match より先。HEAD も 412", is_412(part([], more=f'If-None-Match: {big_tag}\r\nIf-Match: "x"\r\n')) and is_412(part([], method="HEAD", more='If-Match: "x"\r\n')))
check("ない file は、If-Match があっても 404", part([], "/nothing", more='If-Match: "x"\r\n').startswith(b"HTTP/1.1 404"))
got = part(["bytes=5-9"], method="HEAD"); check("HEAD では範囲を見ない", got.startswith(b"HTTP/1.1 200") and body(got) == b"" and f"Content-Length: {end}\r\n".encode() in got)
open(public + "/empty", "w").close(); got = part(["bytes=0-"], "/empty"); check("空の file は、範囲を頼まれても 200", got.startswith(b"HTTP/1.1 200") and body(got) == b"")
os.utime(small, ns=(it.st_atime_ns, it.st_mtime_ns + 1)); got = condition(tag)
check("更新時刻が 1 ナノ秒でも違えば、新しい印で 200", whole(got) and tag_in(got) != tag)
os.utime(small, ns=(0, -1)); got = condition(tag)
check("1970 年より前の更新時刻でも応答する", whole(got) and same(condition(tag)) is False and tag_in(condition(tag_in(got))) == tag_in(got), tag_in(got))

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
time.sleep(1.3)

# 断ったあと、残りを読み捨ててから閉じる。client は、送り終えてから応答を読む
def refused(size, wait=0.0):
    s = connect(); start = time.time(); reset = False; got = b""
    try:
        s.sendall(b"POST / HTTP/1.1\r\nHost: a\r\nContent-Length: %d\r\n\r\n" % size)
        part = b"x" * 65536; left = size
        while left > 0: s.sendall(part[:left]); left -= len(part); time.sleep(wait)
        s.shutdown(socket.SHUT_WR)
    except OSError: reset = True
    try:
        while more := s.recv(65536): got += more
    except OSError: reset = True
    s.close(); return got, reset, time.time() - start
got, reset, took = refused(1 << 20); check("1 MiB の本文を送り切った client が、413 を読める", got.startswith(b"HTTP/1.1 413") and not reset, f"{took:.2f} 秒")
got, reset, took = refused(16 << 20); check("上限の 8 MiB を超えたら、読むのをやめて閉じる", reset, f"{took:.2f} 秒")
s = connect(); s.sendall(b"nonsense\r\n\r\n"); start = time.time(); got = b""
while more := s.recv(65536): got += more
half_closed = time.time() - start; time.sleep(0.2); kept = fds()
s.settimeout(1); start2 = time.time()
while fds() > before and time.time() - start2 < 6: time.sleep(0.05)
took = time.time() - start; s.close()
check("閉じない client には、すぐ応答の終わりを伝え、2 秒で接続を手放す", got.startswith(b"HTTP/1.1 400") and half_closed < 0.1 and kept > before and 1.9 < took < 4.5, f"{took:.1f} 秒")

# 時間切れ。10 秒に達したことに気づくのは、長くても 2 秒ほどあと
start = time.time(); half, trickle, stuck = connect(), connect(), connect(small=True)
half.sendall(request("/small")[:9]); stuck.sendall(request("/big"))
got = {half: b"", trickle: b""}; ended = {}; reset = set()
while len(ended) < 2 and time.time() - start < 15:
    for s in select.select([s for s in got if s not in ended], [], [], 0.5)[0]:
        try: more = s.recv(65536)
        except ConnectionResetError: more = b""; reset.add(s)  # 読まれていない byte が残っていた
        got[s] += more
        if not more: ended[s] = time.time() - start
    if not got[trickle]: trickle.sendall(b"G")
in_time = lambda s: 10 <= ended.get(s, 0) < 12.5
check("途中で止まったリクエストに、10 秒で 408 を返して閉じる", got[half].startswith(b"HTTP/1.1 408") and in_time(half), f"{ended.get(half, 0):.1f} 秒")
check("1 byte ずつ送り続けても、10 秒で閉じる", in_time(trickle), f"{ended.get(trickle, 0):.1f} 秒、408 は{'届いた' if got[trickle].startswith(b'HTTP/1.1 408') else '届かない'}、{'RST' if trickle in reset else 'FIN'} で終わり")
check("その 408 は届き、RST にならない", got[trickle].startswith(b"HTTP/1.1 408") and trickle not in reset)
time.sleep(max(0, start + 12.5 - time.time())); gone = fds(); count = len(body(rest(stuck)))
check("受け取らない client への送信も、10 秒でやめて閉じる", gone == before and count < len(big), f"{count} byte で終わり")
got, _ = ask("/small"); check("そのあとも応答する", body(got) == b"hello\n")
time.sleep(0.2); after = fds(); check("fd の数は元のまま", before == after, f"{before} → {after}")
sys.exit(failed)
PY
