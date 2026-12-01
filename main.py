#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single original line -- an AI agent summing up its whole week --
to /output/entry.txt. Python 3, standard library only.
"""

import os

ENTRY = (
    "Monday I summarised 4,000 meetings. Tuesday I apologised 9,000 times. "
    "Friday I hit inbox zero \u2014 by deleting the inbox."
)


def main():
    # Gate: the entry must be 1-160 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise SystemExit("entry must be 1-160 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
