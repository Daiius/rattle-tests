#!/usr/bin/env python3
"""parser を実際に動かし、`requests.txt` の答えと、別の実装（Node.js の llhttp）の答えに比べる。

  1. 一覧の各例を、答えのとおりに読むか
  2. 一覧の各例を 1 byte ずつ変えたものと、部品から組み立てた入力で、llhttp と同じ読み方をするか

違いのうち、わけの分かっているもの（`why_stricter`・`why_looser`）は種類ごとに数え、ほかは 1 つでもあれば失敗とする。
特に、**両方が受け付けたのに区切る場所が違うもの**は、request smuggling につながるので、必ず失敗にする。
"""
import collections
import json
import random
import re
import struct
import subprocess
import sys

from examples import HERE, load

ROOT = HERE.parent.parent
BYTES = b"\0\t\n\r !+,-./059:;?AGaz\x7f\x80\xff"
SEED = 1
GENERATED = 100_000


def ask(command, inputs):
    data = b"".join(struct.pack("<I", len(it)) + it for it in inputs)
    return subprocess.run(command, input=data, stdout=subprocess.PIPE, check=True).stdout.decode("latin-1").splitlines()


def ours(inputs):
    lines = ask([ROOT / "bazel-bin/httpd/examples/examples"], inputs)
    assert len(lines) == len(inputs), (len(lines), len(inputs))
    found = []
    for input, line in zip(inputs, lines):
        if line == "-":
            found.append(None)
        else:
            method, target, size = map(int, line.split())
            found.append((input[:method], input[method + 1:method + 1 + target], size))
    return found


def theirs(inputs):
    methods, *lines = ask(["node", HERE / "llhttp.js"], inputs)
    assert len(lines) == len(inputs), (len(lines), len(inputs))
    return set(methods.encode().split()), [None if it[0] == "-" else json.loads(it) for it in lines]


def values(head, name):
    pairs = head["headers"]
    return [value for key, value in zip(pairs[::2], pairs[1::2]) if key.lower() == name]


def same_size(input, size, head):
    """リクエスト全体の長さが、llhttp の答えと合うか。chunked の途中なら、llhttp は長さを言わないので、まだ足りないことだけを確かめる。"""
    if values(head, "transfer-encoding"):
        return size > len(input) if head["end"] is None else size == head["end"]
    lengths = values(head, "content-length")
    return size == head["head"] + (int(lengths[0]) if lengths else 0)


def why_stricter(input, head):
    """llhttp が受け付けたのに、こちらが断ってよいわけ。llhttp が読み取った結果だけから決める。"""
    hosts = [it.strip(" \t") for it in values(head, "host")]
    if input[:1] in b"\r\n":
        return "先頭の空行"
    if re.match(rb"[^ ]+(  | [^ ]+  )", input):
        return "1 行目に、空白が 2 つ続く"
    if head["version"] != "1.1":
        return "HTTP/1.1 でない"
    if not re.fullmatch(r"[A-Z-]+", head["method"]):
        return "メソッドが英大文字と `-` だけでない"
    if not re.match(r"/|(?i:http)://[A-Za-z0-9\-._~!$&'()*+,;=:\[\]%]+([/?]|$)", head["target"]):
        return "request target が `/` か `http://host` で始まらない"
    if not re.fullmatch(r"[!-~]+", head["target"]):
        return "request target に、目に見える ASCII でない文字がある"
    if len(hosts) != 1:
        return "Host が 1 つでない"
    if not re.fullmatch(r"[A-Za-z0-9\-._~!$&'()*+,;=:\[\]%]+", hosts[0]):
        return "Host の値が正しくない"
    codings = [it.strip(" \t").lower() for it in values(head, "transfer-encoding")]
    if codings and (codings != ["chunked"] or values(head, "content-length")):
        return "Transfer-Encoding が `chunked` だけでない"
    if codings and head["end"] != "bad" and re.search(rb"[0-9A-Fa-f]{13}", input[head["head"]:]):
        return "chunk の長さが大きすぎる"
    if any(int(it) > 10 ** 15 for it in values(head, "content-length")):
        return "Content-Length が 10^15 より大きい"
    return None


def why_looser(answer, methods):
    """こちらが受け付けたのに、llhttp が断ってよいわけ。"""
    return None if answer[0] in methods else "llhttp が知らないメソッド"


def without_notes(input):
    """chunk の長さのあとの拡張（`;` から行の終わりまで）を除いたもの。"""
    at = input.find(b"\r\n\r\n") + 4
    out = input[:at]
    while it := re.match(rb"([0-9A-Fa-f]+)[ \t]*(;[^\r\n]*)?(\r\n|\r?$)", input[at:]):
        size = int(it[1], 16)
        out, at = out + it[1] + it[3], at + it.end()
        if size == 0:
            break
        out, at = out + input[at:at + size + 2], at + size + 2
    return out + input[at:]


def changed(input):
    """1 byte を消す、2 つにする、別のものにする、間に足す。"""
    for at in range(len(input) + 1):
        for it in BYTES:
            yield input[:at] + bytes([it]) + input[at:]
            if at < len(input):
                yield input[:at] + bytes([it]) + input[at + 1:]
        if at < len(input):
            yield input[:at] + input[at + 1:]
            yield input[:at + 1] + input[at:]


def generated(random):
    """よくある部品を、正しい形にも崩れた形にも組み立てる。"""
    pick = random.choice
    end = lambda: "\r\n" if random.random() < 0.97 else pick(["\n", "\r", "\r\r\n", "\r\n ", ""])
    rows = ["Host: a", "Host: a", "Host: a", "host:b:80", "Host: ", "Content-Length: 5", "content-length:5", "Content-Length: 05",
            "Content-Length: 5, 5", "Content-Length: +5", "Content-Length: 5 ", "Content-Length : 5", "Content-Length:\t6", "Content-Length: ",
            "Transfer-Encoding: chunked", "Transfer-Encoding:chunked", "transfer-encoding: identity", "Transfer-Encoding : chunked",
            "Transfer-Encoding: x, chunked", "Connection: close", "Connection: keep-alive", "Connection: Transfer-Encoding", "X: y", "X:", "X",
            "X y: z", ": z", " X: y", "X: \x00", "X: \xff", "Expect: 100-continue", "Upgrade: h2c"]
    line = pick(["GET", "POST", "HEAD", "PUT", "get", "M-SEARCH", "PATCH"]) + pick([" "] * 9 + ["  "]) + \
        pick(["/", "/a?b", "/%00", "//a", "*", "http://a/", "http://a?b", "http://", "/a#b", "/\xe9"]) + pick([" "] * 9 + ["\t"]) + \
        pick(["HTTP/1.1"] * 9 + ["HTTP/1.0", "HTTP/1.1 ", "HTTP/01.1"])
    text = line + end() + "".join(pick(rows) + end() for _ in range(random.randrange(1, 6))) + end()
    return (text + pick(["", "hello", "0\r\n\r\n", "hello!GET /b HTTP/1.1\r\n"])).encode("latin-1")


def chunked(random):
    """chunked の本文を、正しい形にも崩れた形にも組み立てる。"""
    pick = random.choice
    end = lambda: "\r\n" if random.random() < 0.95 else pick(["\n", "\r", "\r\r\n", ""])
    text = "POST / HTTP/1.1\r\nHost: a\r\nTransfer-Encoding: chunked\r\n\r\n"
    for _ in range(random.randrange(4)):
        size = random.randrange(1, 20)
        data = "".join(pick("a0\r\n;:\xff") for _ in range(size + (random.random() < 0.03)))
        text += pick(["", "", "", "0", "00"]) + pick([f"{size:x}", f"{size:X}"]) + pick(["", "", "", "", ";a", ";a=b", ' ;a="b"', " ", "x"]) + end() + data + end()
    text += pick(["0", "0", "0", "00", "0;a", ""]) + end() + pick(["", "", "", "X: y\r\n", "X:\r\nY: \xff\r\n", "X y\r\n", " X: y\r\n"]) + end()
    text += pick(["", "", "GET / HTTP/1.1\r\n"])
    return text[:random.randrange(len(text))].encode("latin-1") if random.random() < 0.2 else text.encode("latin-1")


def main():
    if not (ROOT / "bazel-bin/httpd/examples/examples").exists():
        sys.exit("先に tools/bazel.sh build //httpd/examples で build する")
    examples = load()
    wrong = [it.name for it, got in zip(examples, ours([it.input for it in examples])) if got != it.answer]
    print(f"一覧: {len(examples) - len(wrong)} / {len(examples)} 件が答えのとおり" + "".join(f"\n  違う: {it}" for it in wrong))

    source = random.Random(SEED)
    inputs = [it.input for it in examples] + [it for one in examples for it in changed(one.input)]
    inputs = list(dict.fromkeys(inputs + [generated(source) for _ in range(GENERATED)] + [chunked(source) for _ in range(GENERATED)]))
    mine, (methods, other) = ours(inputs), theirs(inputs)

    counts, reasons, bad = collections.Counter(), collections.Counter(), []
    for input, answer, head in zip(inputs, mine, other):
        if head and head["end"] == "bad":
            head = None
        if answer is None and head is None:
            counts["どちらも断った"] += 1
        elif answer is None:
            why = why_stricter(input, head)
            if why:
                reasons["こちらだけ断った: " + why] += 1
            else:
                bad.append(("こちらだけ断った", input, head))
        elif head is None:
            why = why_looser(answer, methods)
            if why:
                reasons["こちらだけ受け付けた: " + why] += 1
            else:
                bad.append(("こちらだけ受け付けた", input, answer))
        elif answer[:2] == (head["method"].encode(), head["target"].encode("latin-1")) and same_size(input, answer[2], head):
            counts["どちらも、同じ読み方で受け付けた"] += 1
        else:
            bad.append(("読み方が違う", input, (answer, head)))

    # 拡張の中身は確かめずに読み飛ばすので、崩れた拡張も受け付ける。拡張を除けば llhttp と同じ読み方になることを確かめる
    loose = [(input, without_notes(input)) for kind, input, _ in bad if kind == "こちらだけ受け付けた"]
    if loose:
        fixed = [it for _, it in loose]
        for (input, it), answer, head in zip(loose, ours(fixed), theirs(fixed)[1]):
            if it != input and answer and head and head["end"] != "bad" and same_size(it, answer[2], head):
                reasons["こちらだけ受け付けた: chunk の拡張の形を確かめない"] += 1
                bad = [one for one in bad if one[1] != input]

    print(f"llhttp との比較: {len(inputs)} 件（seed {SEED}）")
    for name, count in counts.most_common() + reasons.most_common():
        print(f"  {count:7} {name}")
    print(f"  {len(bad):7} わけの分からない違い")
    for kind in dict.fromkeys(it[0] for it in bad):
        for _, input, detail in [it for it in bad if it[0] == kind][:12]:
            print(f"    {kind}: {input!r}\n      {detail}")
    sys.exit(bool(wrong or bad))


if __name__ == "__main__":
    main()
