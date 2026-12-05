#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast.

Writes the entry image (one soft egg, cut open, its yolk flowing over
crispy sourdough toast) to entry.png in MAKEFUN_OUTPUT_DIR.

The image is shipped in this repository as entry.png (1024x683, PNG,
1,004,929 bytes) and copied verbatim, so the two grading runs produce
byte-identical output.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_dimensions(path):
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    assert size <= MAX_BYTES, f"entry.png too large: {size} bytes"
    width, height = png_dimensions(src)
    assert width <= MAX_WIDTH and height <= MAX_HEIGHT, (
        f"entry.png too big: {width}x{height}"
    )

    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)

    # Read back and confirm the output is the same file, byte for byte.
    with open(src, "rb") as f:
        original = f.read()
    with open(dst, "rb") as f:
        written = f.read()
    assert written == original, "output differs from shipped entry.png"
    assert len(written) <= MAX_BYTES
    mode = os.stat(dst).st_mode & 0o777
    assert mode == 0o644, f"output mode is {oct(mode)}, expected 0o644"
    print(f"entry.png: {width}x{height}, {len(written)} bytes, mode 0644, gate OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
