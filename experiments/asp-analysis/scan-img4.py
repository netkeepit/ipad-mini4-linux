#!/usr/bin/env python3

import sys
from pathlib import Path


def tlv(data, pos):
    tag = data[pos]
    pos += 1
    length = data[pos]
    pos += 1

    if length & 0x80:
        count = length & 0x7f
        if not 1 <= count <= 4:
            raise ValueError("Invalid DER length")
        length = int.from_bytes(
            data[pos:pos + count], "big"
        )
        pos += count

    end = pos + length

    if end > len(data):
        raise ValueError("Truncated object")

    return tag, pos, end


def scan(path):
    data = path.read_bytes()
    print(f"\n=== {path.name} ===")

    for offset, byte in enumerate(data):
        if byte != 0x30:
            continue

        try:
            tag, start, end = tlv(data, offset)

            tag, a, b = tlv(data, start)
            if tag != 0x16 or data[a:b] != b"IMG4":
                continue

            tag, p, payload_end = tlv(data, b)
            if tag != 0x30 or payload_end > end:
                continue

            fields = []

            for _ in range(3):
                tag, a, b = tlv(data, p)
                if tag != 0x16 or b > payload_end:
                    raise ValueError("Invalid IM4P")
                fields.append(data[a:b].decode("ascii"))
                p = b

            if fields[0] != "IM4P":
                continue

            tag, a, b = tlv(data, p)
            if tag != 0x04 or b > payload_end:
                continue

            print(
                f"offset=0x{offset:08x} "
                f"type={fields[1]} "
                f"container={end-offset} "
                f"payload={b-a} "
                f"version={fields[2]}"
            )

        except (IndexError, ValueError, UnicodeError):
            continue


for filename in sys.argv[1:]:
    scan(Path(filename))
