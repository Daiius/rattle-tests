# 証明の検査に使う image。作り方は ci/build_image.sh、説明は ci/README.md。
FROM debian:trixie-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates curl gcc g++ python3 xz-utils \
 && rm -rf /var/lib/apt/lists/*

ARG BAZELISK=1.31.0
ARG BAZELISK_SHA256=37c6c243a5a0d2cb6a16a74012c108c47ae9eb5c0455251881e66e7f393a4ce1
RUN curl -fsSL -o /usr/local/bin/bazel "https://github.com/bazelbuild/bazelisk/releases/download/v${BAZELISK}/bazelisk-linux-amd64" \
 && echo "${BAZELISK_SHA256}  /usr/local/bin/bazel" | sha256sum -c - \
 && chmod +x /usr/local/bin/bazel

# Rattle の source、コンパイラ、標準ライブラリの検査結果
COPY rattle /work/rattle
COPY ci.bazelrc /etc/rattle-ci.bazelrc
ENV RATTLE_BAZELRC=/etc/rattle-ci.bazelrc

# 小さな crate を 1 つ検査して、検査が image の中で動くことを確かめ、download するもの（Bazel、Rust の toolchain など）を残す。
# 出力は消す。標準ライブラリの検査結果が、固めた形と展開した形で二重に入り、image が 3 GB 大きくなるため。
# 展開し終えた archive（大きい file だけ）も消す。
WORKDIR /work/rattle-tests
COPY warm .
RUN tools/bazel.sh build //next_tick/step3 && bazel clean && bazel shutdown \
 && find /root/.cache/bazel/_bazel_root/cache/repos/v1/content_addressable -type f -size +1M -delete \
 && rm -rf /work/rattle-tests/*
