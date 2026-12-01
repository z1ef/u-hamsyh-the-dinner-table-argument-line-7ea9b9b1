#!/usr/bin/env python3
"""The Dinner Table Argument Line -- make.fun program/v1 entry.

Writes a single sentence, an unpopular food opinion that could spark
an argument at any dinner table, to entry.txt in the output directory.
The opinion: salting food before tasting it is a confession that you
do not trust the cook -- and the twist lands on Dad.

Deterministic: the same sentence on every run. Standard library
only; no network, no secrets, no randomness.
"""

import os
import sys

LINE = (
    "Anyone who salts their food before tasting it is confessing "
    "they don't trust the cook -- including you, Dad."
)

MAX_CHARS = 180


def output_path():
    """Resolve where entry.txt goes.

    The grader sets MAKEFUN_OUTPUT_DIR (its /output); otherwise use a
    local /output when present, else ./output next to the program.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    if not LINE.strip():
        raise ValueError("dinner table line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError("dinner table line exceeds 180 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("dinner table line must be exactly one line")
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back self-check: what landed on disk must be exactly the line.
    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match the dinner table line")
    print(f"wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
