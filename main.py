#!/usr/bin/env python3
"""Entry point for news-image-20261129 (Python 3.13, standard library only).

Writes one image, /output/entry.png, summing up Sunday 29 November 2026
world news. The image itself is committed beside this file (entry.png),
drawn by draw.py in this repository.

The grader runs this in a plain Python image with no Pillow and a
read-only repository directory, so this program tries to re-render first
and falls back to copying the committed image when Pillow is missing.
Either way the output is the same picture, written only to
MAKEFUN_OUTPUT_DIR (or /output when that is unset).

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def png_size(path):
    """Width and height of a PNG from its IHDR chunk, or None."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def check(path):
    """Report any gate limit the picture is past, on stderr."""
    size = os.path.getsize(path)
    dims = png_size(path)
    problems = []
    if size > MAX_BYTES:
        problems.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        problems.append("picture: entry.png is not a PNG I can measure")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_SIDE}x{MAX_SIDE})")
    for line in problems:
        print(f"main.py: {line}", file=sys.stderr)
    return not problems


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    try:
        import draw  # noqa: F401  (needs Pillow; absent in the grader)
        draw.render(target)
    except ImportError:
        # No Pillow in this environment: ship the committed image as-is.
        shutil.copyfile(SOURCE, target)
    check(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
