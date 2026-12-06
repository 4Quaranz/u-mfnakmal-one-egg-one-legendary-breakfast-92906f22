#!/usr/bin/env python3
"""Golden Cloud Omelette — one egg, one legendary breakfast.

Entry for make.fun's "One Egg, One Legendary Breakfast" bounty.

The dish: a single egg, whipped into a tall golden souffle omelette and
torched on top, served on a crispy shredded-potato nest with chili-crisp
oil, chives and flaky salt. The photograph of the finished plate ships
with this entry as entry.png (1024x1024 JPEG, one whole image).

This program hands that photograph to the harness: it copies entry.png
into the harness output directory as /output/entry.png, then proves the
copy is exact by comparing SHA-256 digests. Standard library only; no
network, no clock, no randomness — two runs write identical bytes.
"""

import hashlib
import os
import sys

IMAGE_NAME = "entry.png"
CHUNK = 65536


def digest(path):
    """SHA-256 of a file, read in chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, IMAGE_NAME)

    with open(source, "rb") as src, open(dest, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)

    source_hash = digest(source)
    dest_hash = digest(dest)
    if source_hash != dest_hash:
        print("error: output hash does not match source", file=sys.stderr)
        return 1
    if os.path.getsize(source) != os.path.getsize(dest):
        print("error: output size does not match source", file=sys.stderr)
        return 1
    print("Golden Cloud Omelette — one egg, one legendary breakfast")
    print("wrote %s (%d bytes, %s)" % (dest, os.path.getsize(dest), dest_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
