#!/usr/bin/env python3
"""Hand over the finished news poster for the make.fun bounty.

The poster is already drawn and bundled as ``entry.png`` beside this
script (or wherever ``MAKEFUN_BOT_DIR`` points).  This small launcher
only copies that file into the bounty output folder, then checks that
the copy still fits the entry rules.  It needs no third-party
packages, makes no network requests, and writes identical bytes on
every run.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.png"
BYTE_CEILING = 1_048_576
EDGE_CEILING = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8"


def _directory_from_env(variable: str, fallback: str) -> Path:
    """Resolve one of the two configurable directories from the env."""
    return Path(os.environ.get(variable, fallback))


def _png_size(prefix: bytes) -> tuple[int, int]:
    """Pull width and height from bytes 16-23 of a PNG header."""
    width, height = struct.unpack(">II", prefix[16:24])
    return width, height


def _measure(prefix: bytes) -> tuple[int, int]:
    """Return (width, height) for a PNG, or a neutral pair for a JPEG.

    A JPEG carries its size deeper in the file, in a segment this
    launcher does not parse, so a JPEG reports (0, 0) here and is
    constrained by the byte ceiling alone.  Anything else is rejected.
    """
    if prefix[:8] == PNG_MAGIC:
        return _png_size(prefix)
    if prefix[:2] == JPEG_MAGIC:
        return 0, 0
    raise ValueError("entry.png is neither PNG nor JPEG")


def _assert_acceptable(target: Path) -> None:
    """Refuse to report success if the finished file breaks a rule."""
    size = target.stat().st_size
    if size > BYTE_CEILING:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB limit")
    with target.open("rb") as handle:
        prefix = handle.read(24)
    width, height = _measure(prefix)
    if width > EDGE_CEILING or height > EDGE_CEILING:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")


def _duplicate_poster() -> Path:
    """Place a copy of the bundled poster in the output directory."""
    source_root = _directory_from_env("MAKEFUN_BOT_DIR", "/bot")
    output_root = _directory_from_env("MAKEFUN_OUTPUT_DIR", "/output")
    origin = source_root / ENTRY_FILENAME
    output_root.mkdir(parents=True, exist_ok=True)
    target = output_root / ENTRY_FILENAME
    shutil.copyfile(origin, target)
    return target


def main() -> int:
    """Copy the poster, check the copy, and announce what was written."""
    try:
        target = _duplicate_poster()
        _assert_acceptable(target)
    except (OSError, ValueError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"Wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
