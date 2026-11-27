#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to the output directory.

Stdlib only: the grading sandbox installs nothing, so this file must not
import any third-party package. The page itself is drawn by render.py at
build time; entry.png is committed in the repo.

Output directory, in order: the MAKEFUN_OUTPUT_DIR environment variable,
then a --output flag (or --output=DIR), then /output. The directory is
created if missing. Running twice writes byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main(argv):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        for i, arg in enumerate(argv):
            if arg == "--output" and i + 1 < len(argv):
                out_dir = argv[i + 1]
            elif arg.startswith("--output="):
                out_dir = arg.split("=", 1)[1]
        if not out_dir:
            out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
