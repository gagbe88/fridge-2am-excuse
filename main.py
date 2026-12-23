#!/usr/bin/env python3
"""The 2 AM Fridge Excuse: write the entry line to /output/entry.txt."""

import os
import sys

DEFAULT_OUTPUT = "/output/entry.txt"

LINE = "The snacks vanished at 11:47. I have the footage. I'm in the footage."


def write_entry(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


def main(argv):
    path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
