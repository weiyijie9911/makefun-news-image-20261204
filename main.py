#!/usr/bin/env python3
"""Entry program for make.fun bounty "Sum up 4 December's world news in one image".

Writes one image to /output/entry.png.

This is the simplest program the bounty brief explicitly allows: it copies
an image the repository holds (assets/entry.png). Standard library only,
no network, fully deterministic: two runs write the same bytes.

The image itself was generated locally with Pillow (see generate.py) from
verified 4 December 2026 news, then stored in this repository as
assets/entry.png. This program does not regenerate it at runtime, so it
cannot depend on fonts or libraries that may not exist in the sandbox.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST = "/output/entry.png"
MAX_BYTES = 1024 * 1024  # 1 MiB


def png_dimensions(path):
    """Read width/height from a PNG header using only the standard library."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk where expected")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SRC):
        print(f"missing bundled image: {SRC}", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"bundled image too large: {size} bytes > {MAX_BYTES}",
              file=sys.stderr)
        return 1
    width, height = png_dimensions(SRC)
    if (width, height) != (1024, 1024):
        print(f"bundled image wrong size: {width}x{height}, want 1024x1024",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
