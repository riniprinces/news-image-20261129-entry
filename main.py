#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261129.

Sunday 29 November 2026 in one image: a one-page newspaper with 32 stories.
The three leads are Spain voting in a snap election, Pakistan sending troops
to Saudi Arabia as the Houthi war widens, and Netanyahu meeting Eisenkot on
a rotating premiership. Around them sit a big-numbers row, a region-count
strip, a UTC timeline, a dotted world map with 13 numbered pins, a numbered
ALSO list of 17 more stories, and a DATE CHECK footer that names the big
stories left out because they were first reported on another day.

The newspaper is pre-rendered and shipped in this repository as entry.png.
This program does nothing but copy that file to /output/entry.png, using
only the Python standard library. It needs no network, no Pillow and no
randomness, so two runs always write byte-identical output, and the copy is
checked (PNG magic bytes, size limit, size match) before it is reported.

Run locally with:  python3 main.py
"""
import hashlib
import shutil
import sys
from pathlib import Path

# Every valid PNG starts with these eight bytes.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# The competition caps the entry image at 1 MiB (1048576 bytes).
MAX_BYTES = 1048576

# The rendered newspaper that ships with this repository.
SOURCE = Path(__file__).resolve().parent / "entry.png"

# Where the grader expects the entry image.
DESTINATION = Path("/output") / "entry.png"


def sha256_of(path):
    """SHA-256 hex digest of a file, read in 64 KiB chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def check_source(path):
    """Check the shipped image is a PNG inside the size limit."""
    with open(path, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        raise ValueError(f"{path} is not a PNG file (bad magic bytes)")
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the {MAX_BYTES} limit")
    return size


def run():
    """Copy entry.png to /output/entry.png and confirm the copy."""
    expected = check_source(SOURCE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    copied = DESTINATION.stat().st_size
    if copied != expected:
        raise ValueError(
            f"copy size mismatch: wrote {copied} bytes, expected {expected}"
        )
    print(
        f"wrote {DESTINATION} "
        f"({copied} bytes, sha256 {sha256_of(DESTINATION)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(run())
