#!/usr/bin/env python3
"""Apakah Semua Air Sama — one-line answer.

The program writes a single line (<=140 characters) to /output/entry.txt:
is all water the same, and why?
"""

import os

LINE = (
    "No - one quenches you, one costs $8 at dinner, "
    "and the third is just tap water in a bottle wearing a mountain on its label."
)


def main() -> None:
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} characters -> {path}")


if __name__ == "__main__":
    main()
