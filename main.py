#!/usr/bin/env python3
"""news-image-20261205 entrypoint.

Ships the front-page image of Saturday 5 December 2026's world news
(entry.png, drawn with Pillow by the builder) to /output/entry.png.

No drawing and no network here: the program reads the bundled PNG,
verifies it is one whole, well-formed image of the expected size and
bytes, and writes those exact bytes to the output directory. Both runs
write identical bytes, because the bytes come from the file.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

# Pinned identity of the bundled image (verified locally before commit).
# Pinning the hash means a corrupted or swapped image fails loudly here
# instead of silently reaching the judge as a different picture. The
# values below come from the final render checked just before commit.
IMAGE_SHA256 = "316262c3cee40c8b7c10f2c6241491eee942b03bc12cd53213c8cb0f817c5acc"
IMAGE_BYTES = 132283
IMAGE_WIDTH = 1024
IMAGE_HEIGHT = 1024
BYTE_CAP = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def abort(message):
    print(f"entry: FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def inspect_png(data):
    """Check the bytes are one whole PNG: signature, IHDR size, every
    chunk's CRC, and a closing IEND chunk. Returns (width, height)."""
    if len(data) > BYTE_CAP:
        abort(f"image is {len(data)} bytes, over the 1 MiB cap")
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        abort("not a PNG (bad signature bytes)")
    width = height = None
    closed = False
    pos = 8
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        stop = pos + 8 + length + 4
        if stop > len(data):
            abort(f"chunk {kind!r} runs past the end of the file")
        payload = data[pos + 8:pos + 8 + length]
        (crc,) = struct.unpack(">I", data[pos + 8 + length:stop])
        if zlib.crc32(kind + payload) & 0xFFFFFFFF != crc:
            abort(f"chunk {kind!r} has a bad CRC")
        if kind == b"IHDR":
            if length != 13:
                abort("IHDR is not 13 bytes")
            width, height = struct.unpack(">II", payload[:8])
        if kind == b"IEND":
            closed = True
            if stop != len(data):
                abort("trailing bytes after IEND")
            break
        pos = stop
    if width is None:
        abort("no IHDR chunk found")
    if not closed:
        abort("no IEND chunk found")
    return width, height


def main():
    here = Path(__file__).resolve().parent
    bundled = here / "entry.png"
    if not bundled.is_file():
        abort(f"bundled image missing: {bundled}")
    data = bundled.read_bytes()
    if len(data) != IMAGE_BYTES:
        abort(f"bundled image is {len(data)} bytes, expected {IMAGE_BYTES}")
    if hashlib.sha256(data).hexdigest() != IMAGE_SHA256:
        abort("bundled image sha256 does not match the pinned value")
    width, height = inspect_png(data)
    if (width, height) != (IMAGE_WIDTH, IMAGE_HEIGHT):
        abort(f"image is {width}x{height}, expected "
              f"{IMAGE_WIDTH}x{IMAGE_HEIGHT}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)

    placed = target.read_bytes()
    if len(placed) != IMAGE_BYTES:
        abort("placed copy size does not match the bundled image")
    if hashlib.sha256(placed).hexdigest() != IMAGE_SHA256:
        abort("placed copy sha256 does not match the pinned value")
    print(f"entry: wrote {target} ({len(placed)} bytes, "
          f"{width}x{height} PNG, sha256 {IMAGE_SHA256[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
