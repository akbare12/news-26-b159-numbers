#!/usr/bin/env python3
"""news-image-20261126 entry runner (b159, layout V155).

Revisi 27 Nov: entry.png di-render ulang setelah item ALSO AWACS (cerita
23 Nov) diganti S&P futures +0.5% (26 Nov, terverifikasi); runner ini tidak
berubah secara fungsional -- tetap stdlib-only, copy entry.png saja.

Stdlib-only on purpose: the grader runs this in a bare stdlib venv, so no
PIL / numpy / third-party imports are allowed here. All this script does is
copy the pre-rendered entry.png (built by gen.py with PIL at build time)
into the output directory the grader provides.

Contract (from the bounty kit):
  - read entry.png from the repository root (next to this file)
  - write it to os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"),
    "entry.png")
  - the output must be a valid PNG, 1024x1024, at most 1 MiB
  - exit 0 on success, non-zero with a clear message on any failure

Usage (grader):
    MAKEFUN_OUTPUT_DIR=/some/empty/dir python3 main.py

Usage (local check):
    python3 main.py            # writes ./out/entry.png
"""
import hashlib
import os
import shutil
import sys

MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
ENTRY_NAME = "entry.png"
# Revisi 27 Nov: tidak ada perubahan kontrak -- DST tetap
# os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png").


def fail(message):
    print("main.py: ERROR: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_NAME)
    if not os.path.isfile(src):
        return fail("missing %s next to main.py (%s)" % (ENTRY_NAME, src))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, ENTRY_NAME)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output dir %r: %s" % (out_dir, exc))
    try:
        with open(src, "rb") as fh:
            head = fh.read(len(PNG_MAGIC))
    except OSError as exc:
        return fail("cannot read %s: %s" % (src, exc))
    if head != PNG_MAGIC:
        return fail("%s is not a PNG file (bad magic bytes)" % src)
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        return fail("%s is %d bytes, over the 1 MiB cap" % (src, size))
    if size == 0:
        return fail("%s is empty" % src)
    if size < 1024:
        return fail("%s is suspiciously small (%d bytes)" % (src, size))
    if os.path.abspath(src) == os.path.abspath(dst):
        return fail("source and destination are the same file: %s" % src)
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        return fail("cannot copy to %s: %s" % (dst, exc))
    try:
        with open(dst, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        with open(src, "rb") as fh:
            expect = hashlib.sha256(fh.read()).hexdigest()
    except OSError as exc:
        return fail("cannot verify output: %s" % exc)
    if digest != expect:
        return fail("output sha256 mismatch: got %s want %s" % (digest, expect))
    print("main.py: wrote %s (%d bytes, sha256=%s)" % (dst, size, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
