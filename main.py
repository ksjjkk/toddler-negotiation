#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

Writes one line to /output/entry.txt, in plain English, within
make.fun's 120-character cap. The grader reads /output/entry.txt,
so the file holds exactly the line, with no trailing newline.
"""

import os

LINE = "Okay, I will go to bed, but the broccoli has to apologize first and the monsters under the bed have to sign the treaty."


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert len(LINE) <= 120, f"line is {len(LINE)} chars, over the 120 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
