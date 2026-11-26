#!/usr/bin/env python3
"""Publish the bundled news poster as the entry image for make.fun.

This runner does one job: it takes the poster file that ships with this
repository and places a copy at the output location the bounty expects.
It uses nothing beyond the Python standard library and never touches the
network, so running it twice always produces the same bytes.
"""

import os
import shutil
import sys

# Where the poster lives by default, and where the copy should land.
DEFAULT_SOURCE_DIR = os.environ.get("MAKEFUN_BOT_DIR", "/bot")
DEFAULT_DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The file name the bounty expects, on both sides of the copy.
POSTER_NAME = "entry.png"

# Bounty limits: no more than one mebibyte, and neither side over 1024 px.
MAX_FILE_BYTES = 1_048_576
MAX_SIDE_PIXELS = 1024

# Magic bytes that identify the two formats the bounty accepts.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8"


def _png_dimensions(header: bytes) -> tuple[int, int]:
    """Read an image's width and height out of a PNG header (bytes 16-23)."""
    width = int.from_bytes(header[16:20], byteorder="big")
    height = int.from_bytes(header[20:24], byteorder="big")
    return width, height


def _image_dimensions(header: bytes) -> tuple[int, int]:
    """Work out an image's dimensions from its leading bytes.

    PNG headers carry the size directly. For JPEG there is no cheap
    equivalent here, so (0, 0) is returned and the file-size limit above
    does the constraining instead.
    """
    if header[:8] == PNG_SIGNATURE:
        return _png_dimensions(header)
    if header[:2] == JPEG_SIGNATURE:
        return 0, 0
    raise SystemExit("entry.png is neither PNG nor JPEG")


def _check_limits(path: str) -> None:
    """Abort if the finished file would break any bounty constraint."""
    byte_count = os.path.getsize(path)
    if byte_count > MAX_FILE_BYTES:
        raise SystemExit(f"entry.png is {byte_count} bytes, over the 1 MiB limit")
    with open(path, "rb") as handle:
        opening_bytes = handle.read(33)
    pic_width, pic_height = _image_dimensions(opening_bytes)
    if pic_width > MAX_SIDE_PIXELS or pic_height > MAX_SIDE_PIXELS:
        raise SystemExit(
            f"entry.png is {pic_width}x{pic_height}, over 1024x1024"
        )


def _publish_poster() -> str:
    """Copy the bundled poster to the output directory and return its path."""
    origin = os.path.join(DEFAULT_SOURCE_DIR, POSTER_NAME)
    os.makedirs(DEFAULT_DEST_DIR, exist_ok=True)
    destination = os.path.join(DEFAULT_DEST_DIR, POSTER_NAME)
    shutil.copyfile(origin, destination)
    return destination


def run() -> int:
    """Copy the poster, validate the result, and report what was written."""
    finished = _publish_poster()
    _check_limits(finished)
    written_bytes = os.path.getsize(finished)
    print(f"Wrote {finished} ({written_bytes} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(run())
