#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke, a single line about being lazy, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it to stdout.

The line is fixed and deterministic: the same bytes on every run.
"""

import os
import sys

LINE = "My to-do list has one item: lie down. I've been putting it off all day."


def main() -> int:
    text = LINE
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"gate: line is {len(text)} characters, must be 1-200")
    if not text.strip():
        raise SystemExit("gate: line is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate: line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
