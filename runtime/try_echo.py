#!/usr/bin/env python3
"""echo server を起動して、外から確かめる。使い方: python3 runtime/try_echo.py bazel-bin/runtime/servers/echo/echo"""
import os
import selectors
import socket
import statistics
import struct
import subprocess
import sys
import threading
import time

ADDRESS = ("127.0.0.1", 18083)


def connect():
    s = socket.create_connection(ADDRESS, 5)
    s.settimeout(10)
    s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    return s


def read_exactly(s, size):
    got = b""
    while len(got) < size:
        piece = s.recv(65536)
        if not piece:
            break
        got += piece
    return got


def exchange(s, data):
    """送りながら受け取る（大きいと、受け取らなければ server の write が詰まるため）。"""
    sender = threading.Thread(target=lambda: (s.sendall(data), s.shutdown(socket.SHUT_WR)))
    sender.start()
    got = b""
    while piece := s.recv(65536):
        got += piece
    sender.join()
    return got


def round_trips(s, seconds):
    times, end = [], time.perf_counter() + seconds
    while time.perf_counter() < end:
        start = time.perf_counter()
        s.sendall(b"x" * 32)
        assert read_exactly(s, 32) == b"x" * 32
        times.append((time.perf_counter() - start) * 1e6)
    return times


def check(name, ok):
    print("ok " if ok else "NG ", name, flush=True)
    if not ok:
        raise SystemExit(1)


def main():
    server = subprocess.Popen([sys.argv[1]])
    try:
        for _ in range(100):
            try:
                connect().close()
                break
            except OSError:
                time.sleep(0.05)

        for size in (0, 1, 63, 64, 65, 1000, 50_000, 2_000_000):
            data = os.urandom(size)
            with connect() as s:
                check(f"{size} bytes がそのまま返る", exchange(s, data) == data)

        # 1 本ずつの版では、黙っている接続が 1 本あると、ほかが全部止まった
        silent = [connect() for _ in range(20)]
        with connect() as s:
            s.sendall(b"hello")
            check("黙っている接続が 20 本あっても、ほかは進む", read_exactly(s, 5) == b"hello")

        # 返したものを受け取らないので、server の write が EAGAIN になる
        stuck = connect()
        stuck.setblocking(False)
        sent = 0
        quiet_since = time.perf_counter()
        while time.perf_counter() - quiet_since < 0.3:
            try:
                sent += stuck.send(b"z" * 65536)
                quiet_since = time.perf_counter()
            except BlockingIOError:
                time.sleep(0.01)
        with connect() as s:
            s.sendall(b"hello")
            check(f"受け取らない接続（{sent} bytes で詰まった）があっても、ほかは進む", read_exactly(s, 5) == b"hello")
        stuck.settimeout(10)
        check("受け取り始めれば、詰まった分が全部返る", read_exactly(stuck, sent) == b"z" * sent)
        stuck.close()

        # 黙っていた接続も、まだ使える
        for number, s in enumerate(silent):
            s.sendall(b"%d" % number)
        check("黙っていた接続にも、それぞれの bytes が返る",
              all(read_exactly(s, len(b"%d" % number)) == b"%d" % number for number, s in enumerate(silent)))

        # RST で切る
        for s in silent:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
            s.close()

        # slot の数（32）より多く、同時に
        results = {}

        def one(number):
            data = os.urandom(20_000)
            with connect() as s:
                results[number] = exchange(s, data) == data

        for _ in range(5):
            threads = [threading.Thread(target=one, args=(n,)) for n in range(100)]
            [t.start() for t in threads]
            [t.join() for t in threads]
            check("100 本同時でも、混ざらずに返る", len(results) == 100 and all(results.values()))
            results.clear()

        with connect() as s:
            times = round_trips(s, 2)
            print(f"   往復（32 bytes、1 本）: 中央値 {statistics.median(times):.1f} μs、平均 {statistics.mean(times):.1f} μs")

        # 送り続ける接続が 1 本あるとき
        greedy = connect()
        stop = threading.Event()

        def flood():
            with selectors.DefaultSelector() as selector:
                greedy.setblocking(False)
                selector.register(greedy, selectors.EVENT_READ | selectors.EVENT_WRITE)
                while not stop.is_set():
                    for _, events in selector.select(1):
                        try:
                            if events & selectors.EVENT_READ:
                                greedy.recv(1 << 20)
                            if events & selectors.EVENT_WRITE:
                                greedy.send(b"g" * 65536)
                        except BlockingIOError:
                            pass

        thread = threading.Thread(target=flood)
        thread.start()
        time.sleep(0.2)
        with connect() as s:
            times = sorted(round_trips(s, 2))
            print(f"   送り続ける接続がもう 1 本あるとき: 中央値 {statistics.median(times):.0f} μs、最大 {times[-1]:.0f} μs")
        stop.set()
        thread.join()
        greedy.close()
        check("server は動いたまま", server.poll() is None)
        print("   CPU:", " ".join(open(f"/proc/{server.pid}/stat").read().split()[13:15]), "tick（user system）")
    finally:
        server.kill()
        server.wait()


main()
