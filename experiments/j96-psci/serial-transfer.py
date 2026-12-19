#!/usr/bin/env python3

import argparse
import base64
import hashlib
import re
import time
from pathlib import Path

import serial

parser = argparse.ArgumentParser()
parser.add_argument("port")
parser.add_argument("file", type=Path)
args = parser.parse_args()

name = args.file.name
if not re.fullmatch(r"[A-Za-z0-9._-]+", name):
    raise SystemExit("Invalid filename")

data = args.file.read_bytes()
digest = hashlib.sha256(data).hexdigest()
remote = f"/tmp/kexec-test/{name}"
chunk_size = 2048

with serial.Serial(
    args.port, 115200,
    timeout=0.2,
    write_timeout=10,
    exclusive=True
) as s:

    def command(cmd, timeout=10):
        token = "__ACK_" + str(time.monotonic_ns()) + "__"
        marker = token.encode() + b":0"
        s.write(
            (cmd + "; printf '\\n%s:%s\\n' "
             + token + " \"$?\"\n").encode()
        )
        s.flush()

        buf = b""
        deadline = time.monotonic() + timeout

        while time.monotonic() < deadline:
            buf += s.read(4096)
            if marker + b"\r" in buf or marker + b"\n" in buf:
                return buf
            if re.search(
                re.escape(token.encode()) + rb":[1-9][0-9]*[\r\n]",
                buf
            ):
                raise RuntimeError(repr(buf[-500:]))

        raise TimeoutError(repr(buf[-500:]))

    command("echo TRANSFER_READY")
    command(f"mkdir -p /tmp/kexec-test && : > {remote}")

    start = time.monotonic()

    for offset in range(0, len(data), chunk_size):
        chunk = data[offset:offset + chunk_size]
        encoded = base64.b64encode(chunk).decode()

        command(
            f"printf '%s' '{encoded}' "
            f"| base64 -d >> {remote}"
        )

        done = offset + len(chunk)
        elapsed = max(time.monotonic() - start, 0.001)

        print(
            f"\r{done / len(data):6.1%} "
            f"{done / 1048576:.2f}/"
            f"{len(data) / 1048576:.2f} MiB "
            f"{done / elapsed / 1024:.1f} KiB/s",
            end="", flush=True
        )

    print()
    command(
        f"printf '%s  %s\\n' {digest} {remote} "
        "| sha256sum -c",
        timeout=30
    )

    print("SHA256 VERIFIED:", digest)
    print("TRANSFER COMPLETE:", remote)
