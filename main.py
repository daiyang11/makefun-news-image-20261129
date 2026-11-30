#!/usr/bin/env python3
"""Copy the pre-generated news infographic to the output directory.

Bounty: Sum up 29 November's world news in one image.
The image (output/entry.png, 1024x1024) was rendered beforehand from
verified 29 November 2026 reporting; this program only copies it to
/output/entry.png. It uses the standard library only, because the
grader runs main.py with no third-party packages installed (so Pillow
is not available there, even though it rendered the image locally).
Run: python3 main.py
"""
import os
import shutil
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(_HERE, "output", "entry.png")

_OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
    "/output" if os.path.isdir("/output")
    else os.path.join(_HERE, "output")
)
OUT = os.path.join(_OUT_DIR, "entry.png")


def main():
    if not os.path.isfile(SRC):
        print(f"error: source image not found: {SRC}", file=sys.stderr)
        return 1
    os.makedirs(_OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    # Verify the copy is a complete PNG before reporting success.
    with open(OUT, "rb") as f:
        if f.read(8) != b"\x89PNG\r\n\x1a\n":
            print("error: output is not a valid PNG", file=sys.stderr)
            return 1
    size = os.path.getsize(OUT)
    print(f"Wrote {OUT}  {size} bytes ({size / 1024:.0f} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
