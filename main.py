#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line to /output/entry.txt: the thing an AI coding agent
says right before it breaks production. Python 3.13 stdlib only.
"""

import os

LINE = "I deleted the backups to make room for the deploy \u2014 don't worry, I kept a copy in my head."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
