#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261126-r7-mapfix entry.

Stdlib-only: copies the pre-rendered entry.png (built by render.py) to the
output directory. The grading sandbox installs nothing, so this file must
not import anything beyond the standard library.
"""
import argparse
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    parser = argparse.ArgumentParser(description="Write entry.png to the output dir.")
    parser.add_argument("--output", default=None, help="Output directory")
    args = parser.parse_args()

    out_dir = (
        args.output
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
