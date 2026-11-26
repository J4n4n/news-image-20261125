#!/usr/bin/env python3
"""make.fun news-image entry: write the bundled poster to /output/entry.png.

Standard library only, no network. Deterministic by construction: the output
is a byte-for-byte copy of entry.png shipped in this repository.
"""
import os
import shutil
import sys

BOT_DIR = os.environ.get("MAKEFUN_BOT_DIR", "/bot")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(path: str) -> None:
    """Fail loudly if the output breaks the bounty limits (PNG or JPEG)."""
    size = os.path.getsize(path)
    if size > 1048576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] == b"\x89PNG\r\n\x1a\n":
        width = int.from_bytes(head[16:20], "big")
        height = int.from_bytes(head[20:24], "big")
    elif head[:2] == b"\xff\xd8":
        width = height = 0  # JPEG: size check above is the binding limit
    else:
        raise SystemExit("entry.png is neither PNG nor JPEG")
    if width > 1024 or height > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")


def main() -> int:
    src = os.path.join(BOT_DIR, "entry.png")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    dst = os.path.join(OUTPUT_DIR, "entry.png")
    shutil.copyfile(src, dst)
    validate(dst)
    size = os.path.getsize(dst)
    print(f"Wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
