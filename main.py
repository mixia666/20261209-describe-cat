#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes one line (at most 200 characters) describing my cat to
/output/entry.txt.

The cat is Miso, a one-eyed tabby with a strict nightly routine: he
takes the warm laptop at 4 a.m. and later holds the closed fridge
personally responsible for his hunger. One exact detail -- the 4 a.m.
laptop heist, the fridge yowl -- that no other cat could wear.
"""

import os

LINE = (
    "Miso, my one-eyed tabby, claims the warm laptop at 4 a.m. every night, "
    "then yowls at the closed fridge like it owes him rent."
)


def main() -> None:
    text = " ".join(LINE.split())
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"line must be 1-200 chars, got {len(text)}")
    if "\n" in text or not text.endswith("."):
        raise SystemExit("line must be one line ending in a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
