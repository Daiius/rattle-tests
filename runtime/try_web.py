#!/usr/bin/env python3
"""web server を起動して、外から確かめる（約 20 秒）。使い方: python3 runtime/try_web.py bazel-bin/runtime/web/web"""
import pathlib, socket, statistics, subprocess, sys, threading, time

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
    for byte in GET[:-1]:
        it.sendall(bytes([byte]))
    check(ask(it, GET[-1:]) == same[0], "1 byte ずつ届いても同じ応答")
    for text, want in [
        (b"GET / HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n", b"HTTP/1.1 200"),
        (b"hello\r\n\r\n", b"HTTP/1.1 400"),
        (b"GET / HTTP/1.1\r\nHost: x\r\nA: " + b"a" * 4200, b"HTTP/1.1 431"),
        (b"POST / HTTP/1.1\r\nHost: x\r\nContent-Length: 99999\r\n\r\n", b"HTTP/1.1 413"),
        (GET + GET, b"HTTP/1.1 200"),
    ]:
        it = connect()
        it.sendall(text)
        got = until_closed(it)
        check(got.startswith(want) and b"Connection: close" in got and got.count(b"HTTP/1.1") == 1, f"{want.decode()} を 1 つ返して閉じる{'（RST）' if got.endswith(b'(RST)') else ''}: {text[:24]!r}…")


def many():
    out = []

    def one(path, want):
        it = connect()
        out.append(all(ask(it, b"GET " + path + b" HTTP/1.1\r\nHost: x\r\n\r\n").startswith(want) for _ in range(50)))
        it.close()

    kinds = [(b"/", b"HTTP/1.1 200"), (b"/none", b"HTTP/1.1 404")]
    threads = [threading.Thread(target=one, args=kinds[i % 2]) for i in range(30)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    check(len(out) == 30 and all(out), "30 本同時に 50 回ずつ。応答は混ざらない")


def speed():
    it = connect()
    times = []
    for _ in range(5000):
        start = time.perf_counter()
        ask(it, GET)
        times.append(time.perf_counter() - start)
    print(f"   1 往復: 中央値 {statistics.median(times) * 1e6:.1f} μs、99% は {sorted(times)[4950] * 1e6:.0f} μs 以下")


def drip(it, text, out, name):
    """1 秒に 1 byte ずつ送る。閉じられるまでの秒数と、届いたものを残す"""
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
    slow = [threading.Thread(target=drip, args=(it, GET[:20], dripped, name)) for name, it in [("最初から", connect()), ("1 回応答したあと", again)]]
    [t.start() for t in slow]
    start = time.time()
    kinds = {"何も送らない": b"", "途中まで送る": GET[:20], "1 回応答したあと黙る": GET}
    open_ = {name: connect() for name in kinds}
    for name, text in kinds.items():
        open_[name].sendall(text)
    response(open_["1 回応答したあと黙る"])
    got = {name: until_closed(it) for name, it in open_.items()}
    spent = time.time() - start
    check(9.5 < spent < 12.5, f"時間切れで閉じるまで {spent:.1f} 秒")
    check(got["何も送らない"] == b"" and got["1 回応答したあと黙る"] == b"", "待っているだけの接続は、黙って閉じる")
    check(got["途中まで送る"].startswith(b"HTTP/1.1 408"), "途中まで送って止まった接続には 408")
    [t.join() for t in slow]
    for name, (spent, got) in dripped.items():
        check(9.5 < spent < 13.5 and got.startswith(b"HTTP/1.1 408"), f"{name}、1 秒に 1 byte ずつ送り続けても、{spent:.1f} 秒で切る: {got[:20]!r}")
    check(ask(connect(), GET).startswith(b"HTTP/1.1 200"), "そのあとも応答する")


def main():
    server = subprocess.Popen([sys.argv[1]])
    try:
        time.sleep(0.3)
        basics()
        many()
        speed()
        late()
        check(server.poll() is None, "server は動いたまま")
        ticks = pathlib.Path(f"/proc/{server.pid}/status").read_text()
        print("  ", next(l for l in ticks.splitlines() if l.startswith("VmHWM")))
    finally:
        server.kill()
    sys.exit(failed)


main()
