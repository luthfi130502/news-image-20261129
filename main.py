"""News-image daily entry: place the pre-rendered poster into the output folder.

The picture itself (entry.png, beside this file) sums up Sunday 29 November
2026 in five panels: Spain's election, mines in the Strait of Hormuz, the drone
night over Ukraine, Taiwan's vote, and Shenzhou-23 coming home. This program
only copies it to the grader's output directory and checks the gate limits
(size at most 1 MiB, at most 1024 by 1024 pixels) so a bad file fails loudly
here instead of silently at the gate.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    """Width and height from a PNG header, or None when it is not a PNG."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)

    # The copy must be byte-for-byte the poster we rendered; a short copy
    # would still look like a file but fail the gate's whole-file check.
    def digest(path):
        hasher = hashlib.sha256()
        with open(path, "rb") as handle:
            for chunk in iter(lambda: handle.read(65536), b""):
                hasher.update(chunk)
        return hasher.hexdigest()

    if digest(SOURCE) != digest(target):
        print("copy mismatch: entry.png did not copy cleanly", file=sys.stderr)
        return 1

    problems = []
    size = os.path.getsize(target)
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes, over the {MAX_BYTES} cap")
    dims = png_dimensions(target)
    if dims is None:
        problems.append("entry.png is not a PNG file")
    else:
        width, height = dims
        if width > MAX_SIDE or height > MAX_SIDE:
            problems.append(f"entry.png is {width}x{height}, over 1024x1024")
        print(f"entry.png: {size} bytes, {width}x{height} pixels -> {target}")

    if problems:
        for line in problems:
            print(f"gate refusal: {line}", file=sys.stderr)
        return 1
    print("entry.png is inside the gate limits.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
