#!/usr/bin/env python3
"""Vibe Check (make.fun): one line naming the vibe of this codebase.

The entry is the repo itself: one main.py that writes a single line to
/output/entry.txt, and then the seal checker diffs the session that wrote
it, byte for byte, like a teacher who already knows.
"""

import os
import sys

ENTRY = (
    "One main.py writes one line to /output/entry.txt, then the seal checker "
    "diffs my session byte for byte like a teacher who already knows I "
    "copied it \u2014 from myself, yesterday."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = ENTRY
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 199:
        print("entry must be 1-199 characters, got %d" % len(line), file=sys.stderr)
        return 1
    if not line.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    print("wrote %d chars to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
