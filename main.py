#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
watching it for four billion years, to /output/entry.txt.
"""

import os
import sys

LINE = (
    "Four billion years pulling your tides, and your species finally "
    "looks up \u2014 only to ask if I can see them crying."
)


def resolve_output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw is None or raw == "":
        return os.path.join(os.getcwd(), "out")
    if os.path.isabs(raw):
        return raw
    # Relative path: resolve from the repo root (this file's directory).
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), raw)


def main():
    line = LINE.strip()
    if not line or len(line) > 140 or "\n" in line:
        print("error: line is not a single line of 1-140 characters", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
