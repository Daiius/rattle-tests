#!/usr/bin/env python3
"""echo server の timeout（10 秒）を、外から確かめる。約 20〜30 秒かかる。
使い方: python3 runtime/try_timeout.py bazel-bin/runtime/servers/echo/echo"""
import selectors
import socket
import subprocess
import sys
import time

ADDRESS = ("127.0.0.1", 18083)
SLOTS = 32
# 秒未満を切り捨てた時計で「10 秒を超えた」を決め、server は長くて 1 秒眠るので、10〜12 秒になる
EARLIEST, LATEST = 9.9, 12.5


def connect():
    return socket.create_connection(ADDRESS, 5)


def check(name, ok):
    print("ok " if ok else "NG ", name, flush=True)
    if not ok:
        raise SystemExit(1)


def stuff(s):
    """返されたものを受け取らずに、詰まるまで送る。"""
    s.setblocking(False)
    quiet_since = time.perf_counter()
    while time.perf_counter() - quiet_since < 0.2:
        try:
            s.send(b"z" * 65536)
            quiet_since = time.perf_counter()
        except BlockingIOError:
            time.sleep(0.01)


def main():
    server = subprocess.Popen([sys.argv[1]])
    try:
        for _ in range(100):
            try:
                connect().close()
                break
            except OSError:
                time.sleep(0.05)
        time.sleep(0.2)

        # slot を全部埋める: 受け取らない 1 本、3 秒ごとに話す 1 本、黙っている 30 本
        stuck = connect()
        stuff(stuck)
        stuck_at = time.perf_counter()
        talker = connect()
        talker.settimeout(2)
        silent = [connect() for _ in range(SLOTS - 2)]
        start = time.perf_counter()
        # 33 本目
        late = connect()
        late.setblocking(False)
        late.sendall(b"hello")

        closed, answered, stuck_closed, talks, next_talk = {}, None, None, 0, start + 3
        with selectors.DefaultSelector() as selector:
            for s in silent:
                selector.register(s, selectors.EVENT_READ)
            selector.register(late, selectors.EVENT_READ)
            # 受信は見ない（届いていて当然）。server が閉じると、読み残しがあるので RST で切れる
            selector.register(stuck, 0 | selectors.EVENT_WRITE)
            while (spent := time.perf_counter() - start) < 16 or (stuck_closed is None and spent < 27):
                for key, _ in selector.select(0.1):
                    now = time.perf_counter()
                    if key.fileobj is late:
                        check("33 本目にも、空いたあとで返る", late.recv(100) == b"hello")
                        answered = now - start
                        selector.unregister(late)
                    elif key.fileobj is stuck:
                        if stuck.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR):
                            stuck_closed = now - stuck_at
                            selector.unregister(stuck)
                        else:
                            time.sleep(0.02)
                    else:
                        check("黙っている接続には、何も送らずに閉じる", key.fileobj.recv(100) == b"") if not closed else key.fileobj.recv(100)
                        closed[key.fileobj] = now - start
                        selector.unregister(key.fileobj)
                if time.perf_counter() > next_talk:
                    talker.sendall(b"%d" % talks)
                    assert talker.recv(100) == b"%d" % talks
                    talks, next_talk = talks + 1, next_talk + 3

        times = sorted(closed.values())
        check(f"黙っている {SLOTS - 2} 本は、どれも閉じた", len(times) == SLOTS - 2)
        check(f"閉じるまで {times[0]:.1f}〜{times[-1]:.1f} 秒", EARLIEST < times[0] and times[-1] < LATEST)
        # 打ち切る前の最後の write が少しだけ進むことがある（kernel の buffer が広がるため）。そのときは 10 秒を計り直すので、2 倍かかる
        check(f"受け取らない接続も閉じた（{stuck_closed} 秒）", stuck_closed is not None and EARLIEST < stuck_closed < 2 * LATEST)
        check(f"33 本目が待ったのは {answered} 秒", answered is not None and answered < LATEST)
        talker.sendall(b"still here")
        check(f"3 秒ごとに話す接続は、16 秒たっても切られない（{talks} 回）", talks >= 4 and talker.recv(100) == b"still here")
        check("server は動いたまま", server.poll() is None)
    finally:
        server.kill()
        server.wait()


main()
