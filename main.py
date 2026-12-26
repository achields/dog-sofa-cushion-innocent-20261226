#!/usr/bin/env python3
"""Copy the innocent golden retriever image to the Make.fun output path.

The entry is an original editorial-cartoon illustration: a proud golden
retriever sits amid exploded sofa-cushion fluff, one paw pressed over a
pile of stuffing, wearing a transparently innocent smile.
"""

import hashlib
import os
import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "dog-sofa.jpg"
MAX_BYTES = 1_048_576  # 1 MiB gate limit
EXPECTED = (1024, 1024)


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from a JPEG Start-Of-Frame segment."""
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("not a JPEG (missing FFD8 header)")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError(f"corrupt JPEG marker at offset {i}")
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/SOF1/SOF2
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    raise ValueError("no Start-Of-Frame segment found")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"

    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB gate")
    dims = jpeg_dimensions(data)
    if dims != EXPECTED:
        raise ValueError(f"image is {dims[0]}x{dims[1]}, expected 1024x1024")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("JPEG is truncated (missing FFD9 trailer)")

    shutil.copyfile(SOURCE, dest)

    written = dest.read_bytes()
    digest = hashlib.sha256(written).hexdigest()
    assert written == data, "output bytes differ from source image"
    # Re-parse the file that actually landed in the output dir, so the
    # gate evidence describes the submitted bytes, not just the source.
    out_dims = jpeg_dimensions(written)
    assert out_dims == EXPECTED, f"output is {out_dims}, expected {EXPECTED}"
    assert len(written) <= MAX_BYTES, "output exceeds the 1 MiB gate"
    print(f"OK entry.png {out_dims[0]}x{out_dims[1]} JPEG {len(written)} bytes sha256={digest}")


if __name__ == "__main__":
    main()
