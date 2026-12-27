#!/usr/bin/env python3
"""web server を起動して、外から確かめる（約 35 秒）。使い方: python3 runtime/try_web.py bazel-bin/runtime/servers/web/web

接続の長さの上限は 1 時間なので、ここでは試さない。仕様とコードの両方を短くした版を作れば、`--lifetime 秒` で試せる。"""
import os, pathlib, socket, statistics, subprocess, sys, tempfile, threading, time

PORT = 18084
failed = False


def check(ok, text):
    global failed
    failed |= not ok
    print("ok " if ok else "NG ", text, flush=True)


def connect():
    it = socket.create_connection(("127.0.0.1", PORT))
    it.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    it.settimeout(15)
    return it


def response(it):
    data = b""
    while b"\r\n\r\n" not in data:
        more = it.recv(4096)
        if not more:
            return data
        data += more
    head, body = data.split(b"\r\n\r\n", 1)
    size = int(next(l for l in head.split(b"\r\n") if l.startswith(b"Content-Length")).split(b":")[1])
    while len(body) < size:
        body += it.recv(4096)
    return head + b"\r\n\r\n" + body


def ask(it, text):
    it.sendall(text)
    return response(it)


def until_closed(it):
    """閉じられるまでに届いたもの。読み残しがあるまま閉じられると RST になるが、その前に届いた分は返す"""
    data = b""
    try:
        while more := it.recv(4096):
            data += more
    except ConnectionResetError:
        data += b"(RST)"
    return data


GET = b"GET / HTTP/1.1\r\nHost: x\r\n\r\n"


def basics():
    it = connect()
    same = [ask(it, GET) for _ in range(300)]
    check(len(set(same)) == 1 and same[0].startswith(b"HTTP/1.1 200") and b"verified server" in same[0], "1 本の接続で 300 回応答する（keep-alive）")
    check(ask(it, b"GET /health HTTP/1.1\r\nHost: x\r\n\r\n").endswith(b"\r\n\r\nok\n"), "同じ接続で /health")
    check(ask(it, b"GET /none HTTP/1.1\r\nHost: x\r\n\r\n").startswith(b"HTTP/1.1 404"), "ない path は 404")
    check(ask(it, b"POST / HTTP/1.1\r\nHost: x\r\nContent-Length: 3\r\n\r\nabc").startswith(b"HTTP/1.1 405"), "POST は 405")
    post = b"POST / HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n"
    check(ask(it, post + b"3;a\r\nabc\r\n0\r\nX: y\r\n\r\n").startswith(b"HTTP/1.1 405"), "chunked の POST も 405")
    check(ask(it, b"GET http://x/health HTTP/1.1\r\nHost: x\r\n\r\n").endswith(b"\r\n\r\nok\n"), "その次の、host も書いた request target にも正しく応答する")
    for byte in GET[:-1]:
        it.sendall(bytes([byte]))
    check(ask(it, GET[-1:]) == same[0], "1 byte ずつ届いても同じ応答")
    for text, want in [
        (b"GET / HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n", b"HTTP/1.1 200"),
        (b"hello\r\n\r\n", b"HTTP/1.1 400"),
        (b"GET / HTTP/1.1\r\nHost: x\r\nA: " + b"a" * 4200, b"HTTP/1.1 431"),
        (b"POST / HTTP/1.1\r\nHost: x\r\nContent-Length: 99999\r\n\r\n", b"HTTP/1.1 413"),
        (b"GET /" + b"a" * 4091, b"HTTP/1.1 414"),
        (b"POST / HTTP/1.1\r\nHost: x\r\nContent-Length: 3\r\nExpect: 100-continue\r\n\r\n", b"HTTP/1.1 405"),
        (post.replace(b"\r\n\r\n", b"\r\nContent-Length: 5\r\n\r\n") + b"0\r\n\r\n", b"HTTP/1.1 400"),
        (GET + GET, b"HTTP/1.1 200"),
    ]:
        it = connect()
        it.sendall(text)
        got = until_closed(it)
        check(got.startswith(want) and b"Connection: close" in got and got.count(b"HTTP/1.1") == 1, f"{want.decode()} を 1 つ返して閉じる{'（RST）' if got.endswith(b'(RST)') else ''}: {text[:24]!r}…")


def get(it, path, method=b"GET"):
    return ask(it, method + b" " + path + b" HTTP/1.1\r\nHost: x\r\n\r\n")


def make_files(top):
    """配信する file を用意する。`public/` の外にも 1 つ置く"""
    (top / "secret.txt").write_bytes(b"secret")
    public = top / "public"
    public.mkdir()
    files = {"hello.html": b"<p>hello</p>", "empty.txt": b"", "512.bin": os.urandom(512), "\u65e5\u672c.txt": b"utf-8", "big.bin": os.urandom(65535)}
    for name, text in files.items():
        (public / name).write_bytes(text)
    (public / "toobig.bin").write_bytes(bytes(65536))
    (public / ".env").write_bytes(b"hidden")
    (public / "link.txt").symlink_to("../secret.txt")
    (public / "folder").mkdir()
    (public / "closed.txt").write_bytes(b"closed")
    (public / "closed.txt").chmod(0)
    os.mkfifo(public / "pipe")
    return {name.encode(): text for name, text in files.items()}


def served(files, server):
    it = connect()
    for name, text in files.items():
        path = b"/" + b"".join(b"%%%02X" % b if b > 127 else bytes([b]) for b in name)
        got = get(it, path)
        check(got.startswith(b"HTTP/1.1 200") and got.split(b"\r\n\r\n", 1)[1] == text, f"/{name.decode()}: {len(text)} bytes がそのまま届く")
    it.sendall(b"HEAD /hello.html HTTP/1.1\r\nHost: x\r\n\r\n" + b"")
    head = b""
    while not head.endswith(b"\r\n\r\n"):
        head += it.recv(1)
    check(b"Content-Length: 12" in head and get(it, b"/health").endswith(b"ok\n"), "HEAD は本文なし。同じ接続で次の応答も正しい")
    for path in [b"/none.txt", b"/.env", b"/../secret.txt", b"/%2e%2e/secret.txt", b"/%2e%2e%2fsecret.txt", b"/link.txt", b"/closed.txt", b"/folder", b"/a%00b"]:
        check(b"secret" not in (got := get(connect(), path)) and got.split(b" ")[1] in (b"404", b"400"), f"{path.decode()}: {got.split(b' ')[1].decode()}")
    check(get(it, b"/toobig.bin").startswith(b"HTTP/1.1 500"), "65536 bytes 以上の file は 500")
    print("   /pipe（書き手のいない FIFO）:", get(it, b"/pipe").split(b"\r\n")[0].decode())
    # 受け取らない相手がいても、file は開いたままにならない
    stuck = [connect() for _ in range(20)]
    for one in stuck:
        one.sendall(b"GET /big.bin HTTP/1.1\r\nHost: x\r\n\r\n" * 1)
    time.sleep(0.3)
    opened = [os.readlink(f) for f in pathlib.Path(f"/proc/{server.pid}/fd").iterdir()]
    check(not any("public" in f for f in opened), "応答を送っている間、file は開いていない")
    [one.close() for one in stuck]
    time.sleep(0.2)


def many():
    out = []

    def one(path, want):
        it = connect()
        out.append(all(ask(it, b"GET " + path + b" HTTP/1.1\r\nHost: x\r\n\r\n").startswith(want) for _ in range(50)))
        it.close()

    kinds = [(b"/", b"HTTP/1.1 200"), (b"/none", b"HTTP/1.1 404"), (b"/big.bin", b"HTTP/1.1 200")]
    threads = [threading.Thread(target=one, args=kinds[i % 3]) for i in range(30)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    check(len(out) == 30 and all(out), "30 本同時に 50 回ずつ。応答は混ざらない")


def counted():
    it, got = connect(), []
    for _ in range(1000):
        got.append(ask(it, GET))
    check(all(one.startswith(b"HTTP/1.1 200") and b"Connection: close" not in one for one in got[:999]), "999 個目までは、接続を続けると伝える")
    check(got[999].startswith(b"HTTP/1.1 200") and b"Connection: close" in got[999] and until_closed(it) == b"", "1000 個目の応答で、閉じると伝えて閉じる")


def aged(seconds):
    it = connect()
    start, count = time.time(), 0
    while b"Connection: close" not in (last := ask(it, GET)):
        count += 1
        time.sleep(0.2)
    spent = time.time() - start
    check(seconds <= spent < seconds + 2.5 and last.startswith(b"HTTP/1.1 200") and until_closed(it) == b"", f"{seconds} 秒の上限で、{spent:.1f} 秒後（{count + 1} 個目）の応答で閉じる")


def speed(path, count):
    times = []
    for i in range(count):
        # 1 本の接続で応答するのは 1000 個まで
        if i % 900 == 0:
            it = connect()
        start = time.perf_counter()
        get(it, path)
        times.append(time.perf_counter() - start)
    print(f"   {path.decode()} 1 往復: 中央値 {statistics.median(times) * 1e6:.1f} μs、99% は {sorted(times)[count * 99 // 100] * 1e6:.0f} μs 以下")


def drip(it, text, out, name, wait=0):
    """1 秒に 1 byte ずつ送る。閉じられるまでの秒数と、届いたものを残す"""
    time.sleep(wait)
    start, got = time.time(), b""
    it.settimeout(1)
    for byte in text:
        try:
            it.sendall(bytes([byte]))
            more = it.recv(4096)
            got += more
            if not more:
                break
        except TimeoutError:
            pass
        except OSError:
            break
    out[name] = (time.time() - start, got)


def late():
    # 少しずつ送り続ける相手。1 回ごとに計り直していると、いつまでも切れない
    dripped, again = {}, connect()
    ask(again, GET)
    slow = [threading.Thread(target=drip, args=(it, GET[:20], dripped, name, wait)) for name, it, wait in [("最初から", connect(), 0), ("1 回応答したあと", again, 0), ("8 秒黙ってから", connect(), 8)]]
    [t.start() for t in slow]
    start = time.time()
    kinds = {"何も送らない": b"", "途中まで送る": GET[:20], "HEAD の途中": b"HEAD /he", "1 回応答したあと黙る": GET}
    open_ = {name: connect() for name in kinds}
    for name, text in kinds.items():
        open_[name].sendall(text)
    response(open_["1 回応答したあと黙る"])
    got = {name: until_closed(it) for name, it in open_.items()}
    spent = time.time() - start
    check(9.5 < spent < 12.5, f"時間切れで閉じるまで {spent:.1f} 秒")
    check(got["何も送らない"] == b"" and got["1 回応答したあと黙る"] == b"", "待っているだけの接続は、黙って閉じる")
    check(got["途中まで送る"].startswith(b"HTTP/1.1 408"), "途中まで送って止まった接続には 408")
    check(got["HEAD の途中"].startswith(b"HTTP/1.1 408") and got["HEAD の途中"].endswith(b"\r\n\r\n"), "HEAD の途中なら、408 に本文を付けない")
    [t.join() for t in slow]
    for name, (spent, got) in dripped.items():
        check(9.5 < spent < 13.5 and got.startswith(b"HTTP/1.1 408"), f"{name}、1 秒に 1 byte ずつ送り続けても、送り始めてから {spent:.1f} 秒で切る: {got[:20]!r}")
    check(ask(connect(), GET).startswith(b"HTTP/1.1 200"), "そのあとも応答する")


def main():
    top = tempfile.TemporaryDirectory()
    files = make_files(pathlib.Path(top.name))
    server = subprocess.Popen([pathlib.Path(sys.argv[1]).resolve()], cwd=top.name)
    try:
        time.sleep(0.3)
        if sys.argv[2:3] == ["--lifetime"]:
            aged(int(sys.argv[3]))
            sys.exit(failed)
        basics()
        counted()
        before = len(os.listdir(f"/proc/{server.pid}/fd"))
        served(files, server)
        many()
        time.sleep(0.2)
        check(len(os.listdir(f"/proc/{server.pid}/fd")) <= before, "file descriptor は増えていない")
        speed(b"/", 5000)
        speed(b"/hello.html", 5000)
        speed(b"/big.bin", 1000)
        late()
        check(server.poll() is None, "server は動いたまま")
        ticks = pathlib.Path(f"/proc/{server.pid}/status").read_text()
        print("  ", next(l for l in ticks.splitlines() if l.startswith("VmHWM")))
    finally:
        server.kill()
    sys.exit(failed)


main()
