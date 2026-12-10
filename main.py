#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (1-140 characters) in the voice of the Moon
reviewing Earth after four billion years of watching it, to entry.txt.

The line leans on the Moon's actual job - pulling the tides and
lighting the night - against Earth's inattention: it only looks up
when the Moon is full. The review closes with the rating itself.
"""

import os
import sys

LINE = (
    "Four billion years pulling your tides and lighting your nights, "
    "and you only look up when I'm full. One star."
)


def output_dir():
    """Resolve the output directory from the environment.

    The harness passes the mount as MAKEFUN_OUTPUT_DIR (older kits used
    MAKEFUN_BOT_DIR); never hardcode /input or /output.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_BOT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(f"entry line is {len(line)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
