#!/usr/bin/env python3
"""Sunday 6 December 2026 -- one-page newspaper front page.

Graded entrypoint. It does NOT draw anything: the grader sandbox
has no Pillow, so this program only copies the pre-rendered
entry.png (produced locally by draw.py, which holds the full
drawing program) into the output directory.

Stdlib only -- no third-party imports, no network, no writes
outside the single output file.

Usage: python3 main.py [output.png]
Default output: /output/entry.png
Env: MAKEFUN_OUTPUT_DIR (directory) or OUTPUT_PATH (full path)
"""
import os
import shutil
import struct
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "entry.png")
DEFAULT_OUT = "/output/entry.png"
MAX_BYTES = 1048576


def resolve_out():
    """argv path wins, then MAKEFUN_OUTPUT_DIR, then OUTPUT_PATH."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if outdir:
        return os.path.join(outdir, "entry.png")
    path = os.environ.get("OUTPUT_PATH")
    if path:
        return path
    return DEFAULT_OUT


def self_check(path):
    """Verify the written file: PNG magic, 1024x1024 IHDR, <= 1 MiB."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("self-check failed: not a PNG: %s" % path)
    if head[12:16] != b"IHDR":
        raise SystemExit("self-check failed: no IHDR: %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    size = os.path.getsize(path)
    print("self-check: PNG %dx%d, %d bytes, limit %d bytes"
          % (width, height, size, MAX_BYTES), file=sys.stderr)
    if (width, height) != (1024, 1024):
        raise SystemExit("self-check failed: expected 1024x1024, got "
                         "%dx%d" % (width, height))
    if size > MAX_BYTES:
        raise SystemExit("self-check failed: %d bytes over 1 MiB limit"
                         % size)


def main():
    out = resolve_out()
    outdir = os.path.dirname(out)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    # copyfile, NOT copy: never carry the source's read-only mode over.
    shutil.copyfile(SRC, out)
    os.chmod(out, 0o644)
    self_check(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
