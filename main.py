#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes one line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday.

The program is fully deterministic: no network, no randomness,
no model calls, no input files. It always writes the same line,
and the line is written exactly as-is, with no trailing newline,
so the file holds precisely the one lie, 100 characters.
"""

import os

LINE = "If I don't ship it now I'll think about it all weekend, so shipping it today is basically self-care."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be blank")
    if len(line) > 140:
        raise ValueError("entry line must be at most 140 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
