#!/usr/bin/env python3
"""httpd・runtime の server と nginx の速さを、同じ条件で測る。先に ./check.sh httpd runtime でビルドしておく。

  httpd/bench/bench.py                     ひととおり測る（1 分半ほど）
  httpd/bench/bench.py --rounds 7 --seconds 3   記録に残すとき（10 分ほど）
  httpd/bench/bench.py --check             動くことだけを確かめる（10 秒ほど。数値に意味はない）

server は CPU 2 だけ、負荷をかける oha は CPU 4〜7 だけで動かし、測る順番は毎回混ぜて、中央値を取る。
ほかの処理で CPU が 5% より多く使われていれば、測らずに終わる。測っている間も調べ、使われていた回数を報告する。
要るもの: oha、docker（nginx:alpine）、taskset
"""
import argparse
import json
import os
import pathlib
import random
import socket
import statistics
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[2]
SERVER_CPU, CLIENT_CPUS = "2", "4-7"
SERVERS = {   # 名前: (port, 実行ファイル)
    "epoll": (18082, "httpd/servers/epoll/epoll"),
    "web": (18084, "runtime/servers/web/web"),
    "web_file": (18085, "httpd/servers/web_file/web_file"),
    "nginx": (18090, None),
}
# 同時接続の上限がどれも 32 本なので、それを超える条件は測らない
CASES = [("1 本", 1, True), ("16 本", 16, True), ("32 本", 32, True), ("16 本・毎回つなぎ直す", 16, False)]
PATHS = {"/": "決まったページ", "/bench.css": "1 KiB の file"}
CONTAINER = "rattle-bench-nginx"


def ticks(cpus=None):
    """(使った時間, 全部の時間)。cpus を渡すと、その CPU だけを数える。"""
    used = total = 0
    for line in open("/proc/stat"):
        name, *rest = line.split()
        if name.startswith("cpu") and name != "cpu" and (cpus is None or int(name[3:]) in cpus):
            numbers = list(map(int, rest[:8]))
            total += sum(numbers)
            used += sum(numbers) - numbers[3] - numbers[4]
    return used, total


def busy(before, after):
    return 100 * (after[0] - before[0]) / max(1, after[1] - before[1])


def memory(pids):
    """常駐した大きさの最大（KiB）の合計。"""
    def largest(pid):
        # VmHWM は小さな process では遅れて増えるので、いまの大きさを数え直したものとも比べる
        lines = [*open(f"/proc/{pid}/status"), *open(f"/proc/{pid}/smaps_rollup")]
        return max(int(line.split()[1]) for line in lines if line.startswith(("VmHWM:", "Rss:")))
    return sum(largest(pid) for pid in pids)


def start(name, site):
    port, binary = SERVERS[name]
    with socket.socket() as probe:
        if probe.connect_ex(("127.0.0.1", port)) == 0:
            sys.exit(f"{port} で別の server が動いている。そちらを測ってしまうので、止めてからやり直す")
    if binary is None:
        subprocess.run(["docker", "run", "-d", "--rm", "--name", CONTAINER, "--network", "host",
                        "-v", f"{ROOT}/httpd/bench/nginx.conf:/etc/nginx/nginx.conf:ro", "-v", f"{site}/public:/public:ro",
                        "nginx:alpine"], check=True, stdout=subprocess.DEVNULL)
        process = None
    else:
        process = subprocess.Popen(["taskset", "-c", SERVER_CPU, ROOT / "bazel-bin" / binary], cwd=site, stdout=subprocess.DEVNULL)
    for _ in range(100):
        try:
            socket.create_connection(("127.0.0.1", port), 1).close()
            break
        except OSError:
            time.sleep(0.05)
    else:
        sys.exit(f"{name} が待ち受けを始めない")
    if process:
        if process.poll() is not None:
            sys.exit(f"{name} が起動の途中で終わった")
        return process, [process.pid]
    listed = subprocess.run(["docker", "top", CONTAINER, "-eo", "pid"], check=True, capture_output=True, text=True).stdout
    pids = [int(line) for line in listed.split()[1:]]
    # 1 つ目は master で、リクエストを処理しない
    if any(os.sched_getaffinity(pid) != {int(SERVER_CPU)} for pid in pids[1:]):
        sys.exit("nginx の worker が、CPU 2 に固定されていない")
    return None, pids


def stop(name, process):
    if process:
        process.terminate()
        process.wait()
    elif name == "nginx":
        subprocess.run(["docker", "stop", "-t", "1", CONTAINER], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def measure(port, path, count, keeps, seconds):
    command = ["taskset", "-c", CLIENT_CPUS, "oha", "--no-tui", "--output-format", "json", "-z", f"{seconds}s", "-c", str(count)]
    command += [] if keeps else ["--disable-keepalive"]
    # server の CPU とその片割れ、client の CPU とその片割れを除いた残りで、ほかの処理を見る
    others = {0, 1, 3, 8, 9, 11}
    before = ticks(others)
    done = subprocess.run([*command, f"http://127.0.0.1:{port}{path}"], check=True, capture_output=True, text=True)
    it = json.loads(done.stdout)
    codes = it["statusCodeDistribution"]
    # 終わりの時刻に応答を待っていた分は、oha が deadline として数える。失敗ではない
    errors = {why: n for why, n in it["errorDistribution"].items() if "deadline" not in why}
    return {"rate": sum(codes.values()) / it["summary"]["total"], "p50": it["latencyPercentiles"]["p50"], "p99": it["latencyPercentiles"]["p99"],
            "bad": sum(errors.values()) + sum(n for code, n in codes.items() if code != "200"), "errors": errors, "others": busy(before, ticks(others))}


def main():
    asked = argparse.ArgumentParser()
    asked.add_argument("--rounds", type=int, default=3)
    asked.add_argument("--seconds", type=float, default=1)
    asked.add_argument("--servers", default=",".join(SERVERS))
    asked.add_argument("--check", action="store_true")
    asked = asked.parse_args()
    names = asked.servers.split(",")
    rounds, seconds = (1, 0.2) if asked.check else (asked.rounds, asked.seconds)

    before = ticks()
    time.sleep(2)
    now = busy(before, ticks())
    if now > 5 and not asked.check:
        sys.exit(f"ほかの処理が CPU の {now:.0f}% を使っているので、測らない。空いてからやり直す")

    results, sizes = {}, {name: [] for name in names}
    jobs = [(name, path, case) for name in names for path in PATHS for case in CASES]
    with tempfile.TemporaryDirectory() as site:
        os.chmod(site, 0o755)
        public = pathlib.Path(site, "public")
        public.mkdir()
        pathlib.Path(site, "keys").touch()  # `web_file` の token の表。note は使わないので空
        (public / "bench.css").write_bytes(b"a" * 1023 + b"\n")
        for _ in range(rounds):
            for name in random.sample(names, len(names)):
                process = None
                try:
                    process, pids = start(name, site)
                    mine = [job for job in jobs if job[0] == name]
                    for _, path, case in random.sample(mine, len(mine)):
                        results.setdefault((name, path, case[0]), []).append(measure(SERVERS[name][0], path, *case[1:], seconds))
                    sizes[name].append(memory(pids))
                finally:
                    stop(name, process)

    for path, what in PATHS.items():
        print(f"\n### `GET {path}`（{what}）\n\n| 接続 | server | requests/s | p50 (μs) | p99 (μs) | 失敗 |\n|---|---|---|---|---|---|")
        for case, *_ in CASES:
            for name in names:
                runs = results[name, path, case]
                middle = lambda key: statistics.median(run[key] for run in runs)
                print(f"| {case} | {name} | {middle('rate'):,.0f} | {middle('p50') * 1e6:.0f} | {middle('p99') * 1e6:.0f} | {sum(run['bad'] for run in runs)} |")
    print("\n### 常駐メモリの最大\n\n| server | KiB |\n|---|---|")
    for name in names:
        print(f"| {name} | {statistics.median(sizes[name]):,.0f} |")
    disturbed = sum(run["others"] > 5 for runs in results.values() for run in runs)
    print(f"\n{rounds} 回ずつ、1 回 {seconds} 秒。ほかの処理が動いていた測定: {disturbed} / {sum(map(len, results.values()))}")
    errors = {name + " " + why for (name, *_), runs in results.items() for run in runs for why in run["errors"]}
    print("\n".join(sorted(errors)))
    if asked.check:
        print("**これは動作の確認で、数値に意味はない。**")
    (ROOT / "out").mkdir(exist_ok=True)
    if not asked.check:
        (ROOT / "out/bench.json").write_text(json.dumps({" ".join(key): runs for key, runs in results.items()}, ensure_ascii=False, indent=1))


main()
