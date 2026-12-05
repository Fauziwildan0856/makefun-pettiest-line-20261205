#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (1-140 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
validates the gate, then reads it back and compares it byte for byte.
Standard library only.
"""

import os
import sys

ENTRY = (
    "Google Photos surprised me with a memory video of my ex \u2014 "
    "on my wedding morning, set to our song, in high definition."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        print(
            "error: entry is %d characters, must be %d-%d"
            % (len(ENTRY), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line (no newline)", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if open(path, "rb").read() != ENTRY.encode("utf-8"):
        print("error: byte-level read-back mismatch", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
