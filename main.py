#!/usr/bin/env python3
"""Writes the single-line bounty entry to $OUTPUT_DIR/entry.txt."""

import os
import sys

# STEP 4 final: denial then conviction; punch lands on "finale", nothing explained.
ENTRY = "My family isn't dramatic, but our group chat has a season finale"


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 200:
        print("LEN=%d" % len(ENTRY))
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print("LEN=%d" % len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
