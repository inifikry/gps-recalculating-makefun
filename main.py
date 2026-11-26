#!/usr/bin/env python3
"""One Line, One Laugh -- make.fun entry.

Writes a single funny line to /output/entry.txt.

The joke: a GPS recalculating sounds exactly like a disappointed
mother. One line, one twist, no setup paragraph, no meme, no shared
knowledge needed -- it lands on a single read.
"""

import os

LINE = "My GPS says 'recalculating' in the exact tone my mom uses when she's disappointed in me."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, over {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
