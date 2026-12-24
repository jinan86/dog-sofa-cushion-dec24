#!/usr/bin/env python3
"""Copy the entry image to /output/entry.png.

Entry for the make.fun competition "One Image: Dog Pretending It
Never Touched the Sofa Cushion". The image shows a golden retriever
sitting proudly in the middle of an exploded teal sofa cushion,
fluff everywhere and on its head, wearing a wide-eyed innocent
smile that insists nothing happened. The gate wants a whole PNG
or JPEG of exactly 1024x1024 pixels and at most 1 MiB, written
to /output/entry.png.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_NAME = "dog-sofa-cushion.jpg"
MAX_BYTES = 1_048_576
EXPECTED = (1024, 1024)


def jpeg_dimensions(data: bytes) -> tuple:
    """Read (width, height) from a JPEG's start-of-frame marker."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        raise ValueError("entry image is not a JPEG")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker stream")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xDA:  # start of scan: no frame header found
            break
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + length
    raise ValueError("no JPEG frame header found")


def validate(path: str) -> bytes:
    """Check the bundled image against the gate before copying it."""
    with open(path, "rb") as fh:
        data = fh.read()
    if not data:
        raise ValueError("entry image is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry image is {len(data)} bytes, over {MAX_BYTES}")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("entry image is not a whole JPEG (no end marker)")
    size = jpeg_dimensions(data)
    if size != EXPECTED:
        raise ValueError(f"entry image is {size[0]}x{size[1]}, want 1024x1024")
    return data


def main() -> int:
    source = os.path.join(HERE, IMAGE_NAME)
    original = validate(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, out_path)
    # The copy must be byte-identical to the validated image, so the
    # judge sees exactly the picture that passed the gate checks and
    # every run produces the same deterministic output.
    written = validate(out_path)
    if written != original:
        raise ValueError("written entry differs from the bundled image")
    return 0


if __name__ == "__main__":
    sys.exit(main())
