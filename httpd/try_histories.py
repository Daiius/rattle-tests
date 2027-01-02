#!/usr/bin/env python3
"""`web_file` の login・logout・note の操作の列を自動で作り、小さな model と本物の server の両方に流して、応答を比べる。

証明が言うのは「漏らさない」までで、「logout が効く」「追加した note が見える」は言えない（docs/shared-state.md）。何手かの列で決まる、その部分を試す。
model は、利用者が頼る規則だけを書いたもの。server の作り（表や token の読み方）は写していない。
  httpd/try_histories.py                      列を 300 本
  httpd/try_histories.py --count 2000 --seed 7
  httpd/try_histories.py --bin 壊した版の実行ファイル
session の値は毎回違う乱数なので、同じ seed でも値まで同じにはならない。値によって起きる誤りは、動かすたびに見つかったり見つからなかったりする。
専用の network namespace の中で動かすので、ほかの試験と同時に実行してよい。先に ./check.sh httpd でビルドしておく。
"""
import argparse
import collections
import os
import pathlib
import random
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = ("127.0.0.1", 18085)
TOKENS = {"ann": b"0123456789abcdef0123456789abcdef", "bob": b"fedcba9876543210fedcba9876543210"}
STRANGER = b"f" * 32
UNKNOWN = b"0" * 64
SITES = {"here": b"same-origin", "other": b"cross-site", "unsaid": None}
MOST_SESSIONS = 8
# 列が届いてほしい場面。300 本以上流して 1 つも届かなければ、試験の側が弱くなっているので失敗にする
SCENES = ["token で note に届く", "cookie で note に届く", "本人が決まらない", "ほかの site からの cookie", "生きた session の logout", "終わった session の logout",
          "上限で一番古いものが終わる", "止めていたリクエストの続き"]

# 操作は辞書。who は名乗り方で、("token", 名前)・("cookie", login の番号)・("both", 名前, login の番号)・("nothing",)。
# login の番号は、その操作の id。列を縮めて login が消えたら、知らない値として送る


# ---- model

class Model:
    """いまの状態から、正しい応答を決める。"""

    def __init__(self):
        self.sessions = []  # (login の id, 利用者)。古い順
        self.notes = collections.defaultdict(list)
        self.reached = collections.Counter()

    def caller(self, op):
        kind, *rest = op["who"]
        if kind == "token":
            return rest[0] if rest[0] in TOKENS else None
        if kind != "cookie":
            return None
        if op["kind"] in ("add", "logout") and op["site"] != "here":
            self.reached["ほかの site からの cookie"] += 1
            return None
        return next((user for name, user in self.sessions if name == rest[0]), None)

    def answer(self, op):
        """(status, 本文)。本文が None なら比べない。401 は、いつも同じ byte 列であることを別に見る。"""
        kind, caller = op["kind"], self.caller(op)
        if kind == "login":
            if op["who"][0] != "token" or caller is None:
                return 401, None
            own = [it for it in self.sessions if it[1] == caller]
            if len(own) == MOST_SESSIONS:
                self.reached["上限で一番古いものが終わる"] += 1
                self.sessions.remove(own[0])
            self.sessions.append((op["id"], caller))
            return 200, b"logged in\r\n"
        if kind == "logout":
            if op["who"][0] != "cookie" or op["site"] != "here":
                return 401, None
            self.reached["生きた session の logout" if caller else "終わった session の logout"] += 1
            self.sessions = [it for it in self.sessions if it[0] != op["who"][1]]
            return 200, b"logged out\r\n"
        if caller is None:
            self.reached["本人が決まらない"] += 1
            return 401, None
        self.reached["cookie で note に届く" if op["who"][0] == "cookie" else "token で note に届く"] += 1
        own = self.notes[caller]
        if kind == "add":
            own.append(op["words"])
            return 201, b"%d\r\n" % (len(own) - 1)
        if kind == "list":
            return 200, b"".join(b"%d\n%s\n" % (len(it), it) for it in own)
        return (200, own[op["place"]]) if op["place"] < len(own) else (404, None)


# ---- 本物の server

class Broken(Exception):
    pass


class Server:
    def __init__(self, binary, site):
        self.log = open(site / "log", "wb")
        self.site, self.conns, self.values = site, {}, {}
        self.process = subprocess.Popen([binary], cwd=site, stdout=self.log)
        for _ in range(200):
            try:
                socket.create_connection(PORT).close()
                return
            except ConnectionRefusedError:
                time.sleep(0.005)
        raise Broken("server が待ち受けない")

    def stop(self):
        for conn in self.conns.values():
            conn.close()
        self.process.terminate()
        self.process.wait()
        self.log.close()

    def value(self, login):
        return self.values.get(login, UNKNOWN)

    def request(self, op):
        method, path = {"login": (b"POST", b"/session"), "logout": (b"DELETE", b"/session"), "add": (b"POST", b"/notes"),
                        "list": (b"GET", b"/notes"), "one": (b"GET", b"/notes/%d" % op.get("place", 0))}[op["kind"]]
        kind, *rest = op["who"]
        lines = []
        if kind in ("token", "both"):
            lines.append(b"Authorization: Bearer " + TOKENS.get(rest[0], STRANGER))
        if kind in ("cookie", "both"):
            lines.append(b"Cookie: __Host-session=" + self.value(rest[-1]))
        if SITES[op["site"]]:
            lines.append(b"Sec-Fetch-Site: " + SITES[op["site"]])
        if op["kind"] == "add":
            lines.append(b"Content-Length: %d" % len(op["words"]))
        return b"\r\n".join([method + b" " + path + b" HTTP/1.1", b"Host: a", *lines, b"", op.get("words", b"")])

    def connect(self, name):
        if name not in self.conns:
            self.conns[name] = socket.create_connection(PORT)
            self.conns[name].settimeout(5)
            self.conns[name].setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)  # 2 回に分けて送るとき、ACK を待たない
        return self.conns[name]

    def read(self, name):
        """(status, 日付を除いた header, 本文)"""
        conn, got = self.conns[name], b""
        while b"\r\n\r\n" not in got:
            more = conn.recv(65536)
            if not more:
                raise Broken("応答の途中で切れた")
            got += more
        head, body = got.split(b"\r\n\r\n", 1)
        size = int(re.search(rb"Content-Length: (\d+)", head)[1])
        while len(body) < size:
            more = conn.recv(65536)
            if not more:
                raise Broken("本文の途中で切れた")
            body += more
        if b"\r\nConnection: close" in head:
            conn.close()
            del self.conns[name]
        return int(head.split()[1]), re.sub(rb"\r\nDate: [^\r]*", b"", head), body


# ---- 列を作る

def generate(rng):
    """列を 1 本。利用者と session を偏らせ、同じものに何度も触れるようにする。"""
    size, heavy = rng.randint(3, 40), rng.random() < 0.25  # heavy は login が多く、上限に届く列
    lead, logins, ops, held = rng.choice(list(TOKENS)), [], [], []

    def session():
        return rng.choice(logins[-3:] if rng.random() < 0.5 else logins) if logins and rng.random() < 0.95 else -1

    def who(cookies):
        dice = rng.random()
        if dice < cookies:
            return ("cookie", session())
        if dice < 0.9:
            return ("token", lead if rng.random() < 0.6 else rng.choice([*TOKENS, "stranger"]))
        return rng.choice([("nothing",), ("both", rng.choice(list(TOKENS)), session())])

    for number in range(size):
        if held and rng.random() < 0.3:
            ops.append({"kind": "finish", "id": number, "of": held.pop(rng.randrange(len(held)))})
            continue
        kind = rng.choices(["login", "logout", "list", "one", "add"], [12 if heavy else 4, 2, 4, 2, 4])[0]
        op = {"kind": kind, "id": number, "who": who({"login": 0.05, "logout": 0.9}.get(kind, 0.65)),
              "site": rng.choices(list(SITES), [6, 1, 1])[0], "conn": rng.randrange(4)}
        if kind == "add":
            op["words"] = bytes(rng.choices(b"ab\n\r0\xff", k=rng.randint(0, 6)))
        if kind == "one":
            op["place"] = rng.randint(0, 4)
        if rng.random() < 0.25:
            op["hold"] = rng.random()  # この割合のところで送るのを止め、`finish` で残りを送る
            held.append(number)
        if kind == "login":
            logins.append(number)
        ops.append(op)
    return ops


# ---- 両方に流して比べる

def play(ops, binary, site):
    """食い違いの説明（なければ None）と、届いた場面。"""
    model, server, held = Model(), Server(binary, site), {}
    try:
        server.connect("first").sendall(b"GET /notes HTTP/1.1\r\nHost: a\r\n\r\n")
        nobody = server.read("first")

        def finish(op, name, rest):
            """残りを送り、応答を比べる。model は、リクエストがそろったこの時点で動かす。"""
            if rest:
                server.conns[name].sendall(rest)
            status, head, body = server.read(name)
            expected, text = model.answer(op)
            shown = {"操作": op, "model": (expected, text), "server": (status, body)}
            if status != expected or text is not None and body != text:
                return shown
            closes = b"\r\nConnection: close"
            if status == 401 and (head.replace(closes, b""), body) != (nobody[1].replace(closes, b""), nobody[2]):
                return {**shown, "理由": "401 の中身が、名乗らないときと違う"}
            given = re.search(rb"\r\nSet-Cookie: __Host-session=([0-9a-f]{64});", head)
            if bool(given) != (op["kind"] == "login" and status == 200):
                return {**shown, "理由": "session の値を渡すところが違う"}
            if given:
                if given[1] in server.values.values():
                    return {**shown, "理由": "前と同じ値を渡した"}
                head = head.replace(given[1], b"")
                server.values[op["id"]] = given[1]
            if any(value in head + body for value in server.values.values()):
                return {**shown, "理由": "login の Set-Cookie のほかに session の値がある"}
            return None

        def step(op):
            if op["kind"] == "finish":
                if op["of"] not in held:
                    return None
                model.reached["止めていたリクエストの続き"] += 1
                return finish(*held.pop(op["of"]))
            name = op["conn"] if all(it[1] != op["conn"] for it in held.values()) else f"own-{op['id']}"
            if op["who"][0] in ("cookie", "both") and op["who"][-1] not in server.values:
                # まだ応答を受け取っていない login の値は、client も知らない
                op = {**op, "who": (*op["who"][:-1], -1)}
            sent = server.request(op)
            conn = server.connect(name)
            if "hold" in op:
                cut = 1 + int(op["hold"] * (len(sent) - 2))
                conn.sendall(sent[:cut])
                held[op["id"]] = (op, name, sent[cut:])
                return None
            conn.sendall(sent)
            return finish(op, name, b"")

        # 最後に、どの session と token からも一覧を読み、残った状態が同じかを見る
        last = [{"kind": "finish", "id": -1, "of": op["id"]} for op in ops if "hold" in op]
        last += [{"kind": "list", "id": -1, "who": ("cookie", op["id"]), "site": "here", "conn": 0} for op in ops if op["kind"] == "login"]
        last += [{"kind": "list", "id": -1, "who": ("token", name), "site": "here", "conn": 0} for name in TOKENS]
        for op in [*ops, *last]:
            try:
                wrong = step(op)
            except (Broken, OSError) as it:
                wrong = {"操作": op, "理由": f"{type(it).__name__}: {it}"}
            if wrong:
                return wrong, model.reached
        log = (site / "log").read_bytes()
        if any(secret in log for secret in [*TOKENS.values(), *server.values.values()]):
            return {"理由": "ログに token か session の値がある"}, model.reached
        return None, model.reached
    finally:
        server.stop()


def shrink(ops, wrong, binary, site):
    """食い違いが残るかぎり、操作を減らす。"""
    size = len(ops) // 2
    while size:
        at = 0
        while at < len(ops):
            fewer = ops[:at] + ops[at + size:]
            still, _ = play(fewer, binary, site)
            if still:
                ops, wrong = fewer, still
            else:
                at += size
        size //= 2
    return ops, wrong


def main():
    asked = argparse.ArgumentParser()
    asked.add_argument("--count", type=int, default=300)
    asked.add_argument("--seed", type=int, default=20270102)
    asked.add_argument("--bin", default=ROOT / "bazel-bin/httpd/servers/web_file/web_file", type=pathlib.Path)
    asked.add_argument("--inside", action="store_true", help=argparse.SUPPRESS)
    given = asked.parse_args()
    if not os.access(given.bin, os.X_OK):
        sys.exit(f"先にビルドする: {given.bin}")
    if not given.inside:
        os.execvp("unshare", ["unshare", "-rn", sys.executable, os.path.abspath(__file__), *sys.argv[1:], "--inside"])
    subprocess.run(["ip", "link", "set", "lo", "up"], check=True)
    site = pathlib.Path(tempfile.mkdtemp())
    try:
        (site / "public").mkdir()
        (site / "keys").write_bytes(b"1 %s\n2 %s\n" % (TOKENS["ann"], TOKENS["bob"]))
        reached, started = collections.Counter(), time.monotonic()
        for number in range(given.count):
            ops = generate(random.Random(f"{given.seed}/{number}"))
            wrong, seen = play(ops, given.bin.resolve(), site)
            reached.update(seen.keys())
            if wrong:
                short, wrong = shrink(ops, wrong, given.bin.resolve(), site)
                print(f"NG  {number + 1} 本目の列（{len(ops)} 手。{len(short)} 手に縮めた）")
                for op in short:
                    print("   ", op)
                print("  食い違い:", wrong)
                sys.exit(1)
        print(f"ok  {given.count} 本の列で、model と server の応答が同じ（{time.monotonic() - started:.1f} 秒）")
        for name in SCENES:
            print(f"    {name}: {reached[name]} 本")
        if given.count >= 300 and not all(reached[name] for name in SCENES):
            sys.exit("NG  届かなかった場面がある")
    finally:
        shutil.rmtree(site)


main()
