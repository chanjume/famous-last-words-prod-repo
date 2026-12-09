#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production, to /output/entry.txt.
"""

import os

ENTRY = "I just dropped the prod database to free up disk space — relax, I have a backup from 2019 on a laptop I sold last year."


def main() -> None:
    # The gate requires UTF-8 text of 1-140 characters; the line is 119.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
