#!/usr/bin/env bash
# `web_file` が、正しくない token の表（`keys`）では起動しないことを確かめる。数秒で終わる。先に ./check.sh httpd でビルドしておく。
#   専用の network namespace の中で動かすので、ほかの試験と同時に実行してよい。
set -u; cd "$(dirname "$0")/.."
export BIN=$PWD/bazel-bin/httpd/servers/web_file/web_file
[ -x "$BIN" ] || { echo "先に ./check.sh httpd でビルドする" >&2; exit 2; }
if [ "${1:-}" != inside ]; then
  unshare -rn true 2>/dev/null || { echo "unshare が使えないので、確かめられない" >&2; exit 2; }
  exec timeout 60 unshare -rn "$PWD/httpd/try_keys.sh" inside
fi
ip link set lo up
site=$(mktemp -d); trap 'rm -r $site' EXIT; mkdir $site/public; cd $site
python3 - <<'PY'
import os, socket, subprocess, sys, time
failed = 0; A, B = b"0123456789abcdef0123456789abcdef", b"fedcba9876543210fedcba9876543210"
def check(name, good, value=""):
    global failed; failed |= not good; print("ok " if good else "NG ", name, "|", value, flush=True)
def status(token):
    with socket.create_connection(("127.0.0.1", 18085)) as s:
        s.settimeout(5); s.sendall(b"GET /notes HTTP/1.1\r\nHost: a\r\nConnection: close\r\nAuthorization: Bearer " + token + b"\r\n\r\n")
        return int(s.recv(4096).split()[1])
def start(contents):
    """起動したら process、終わったら exit code"""
    if os.path.lexists("keys"): os.remove("keys")
    if contents is not None: open("keys", "wb").write(contents)
    return run()
def run():
    p = subprocess.Popen([os.environ["BIN"]], stdout=subprocess.DEVNULL)
    for _ in range(100):
        if p.poll() is not None: return p.returncode
        try: socket.create_connection(("127.0.0.1", 18085)).close(); return p
        except ConnectionRefusedError: time.sleep(0.02)
    p.kill(); p.wait(); return "応答しない"
def sized(size):
    """`size` byte の、形の正しい表。1 行は 35 byte で、余りは最初の番号の前の 0 で埋める"""
    lines = b"".join(b"%d %032d\n" % (n % 10, n) for n in range(size // 35)); return lines.rjust(size, b"0")
def stop(p): p.terminate(); return p.wait(20)
for name, contents in (
    ("file がない", None), ("31 文字の token", b"1 " + A[:-1] + b"\n"), ("同じ token が 2 回", b"1 " + A + b"\n2 " + B + b"\n3 " + A + b"\n"),
    ("同じ行が 2 回", (b"1 " + A + b"\n") * 2), ("最後の改行がない", b"1 " + A), ("番号がない", A + b"\n"), ("番号が数でない", b"ann " + A + b"\n"),
    ("番号が大きすぎる", b"1000000001 " + A + b"\n"), ("token に空白", b"1 " + A + b" x\n"), ("CRLF の改行", b"1 " + A + b"\r\n"),
    ("空の行", b"1 " + A + b"\n\n"), ("2 行目だけ正しくない", b"1 " + A + b"\n2 short\n"), ("64 KiB ちょうど（形は正しい）", sized(65536))):
    got = start(contents)
    check("起動しない: " + name, got == 1, got if isinstance(got, (int, str)) else "起動した")
    if isinstance(got, subprocess.Popen): stop(got)
os.remove("keys"); open("real", "wb").write(b"1 " + A + b"\n"); os.symlink("real", "keys")
got = run(); check("起動しない: symlink", got == 1, got if isinstance(got, (int, str)) else "起動した")
if isinstance(got, subprocess.Popen): stop(got)
p = start(b""); ok = isinstance(p, subprocess.Popen)
check("空なら起動し、誰にも note を見せない", ok and status(A) == 401)
if ok: check("正常に終わる", stop(p) == 0)
p = start(sized(65535)); ok = isinstance(p, subprocess.Popen)
check("65535 byte なら起動し、最後の行も使える", ok and status(b"%032d" % (65535 // 35 - 1)) == 200)
if ok: stop(p)
p = start(b"7 " + A + b"\n007 " + B + b"\n"); ok = isinstance(p, subprocess.Popen)
check("1 人が 2 つの token を持てる", ok and status(A) == 200 and status(B) == 200)
if ok:
    open("keys", "wb").write(b"1 " + B + b"\n"); check("動いている間に書き換えても、表は変わらない", status(A) == 200)
    stop(p)
sys.exit(failed)
PY
