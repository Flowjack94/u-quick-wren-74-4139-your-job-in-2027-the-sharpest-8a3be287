#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes a single line about what AI does to a barista's job by 2027
to <output>/entry.txt. Standard library only; no network, no reads
outside this repository.
"""

import os

LINE = (
    "By 2027 my AI barista will remember 214 regulars' orders, "
    "steam the milk perfectly, and still spell my name wrong on the cup."
)

# The gate requires 1 to 140 characters of UTF-8 text, single sentence.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"


def main():
    # Task input dir is unused by this entry, but read with the
    # documented fallback like the output dir.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
