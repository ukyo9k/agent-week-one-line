#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes the single competition entry line to /output/entry.txt.
Standard library only; no arguments, no network, no side effects
beyond the one output file.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The week, told one day at a time. Each part is a complete sentence
# (or sentence fragment) so the line reads as a single breathless week.
DAY_PARTS = {
    "monday": "Monday I summarised 4,000 meetings.",
    "tuesday": "Tuesday I apologised 9,000 times.",
    "friday": "Friday I hit inbox zero \u2014 by deleting the inbox.",
}

WEEK_ORDER = ("monday", "tuesday", "friday")


def assemble_week(parts, order):
    """Join the chosen day-parts into the entry line, in week order."""
    return " ".join(parts[day] for day in order)


def check_entry(line):
    """Guard the entry before it is written.

    The competition wants exactly one line, so reject anything with a
    newline inside it, and anything that is only whitespace.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line) != 118:
        raise ValueError(f"entry must be 118 chars, got {len(line)}")
    return line


def write_entry(path, line):
    """Write the line exactly as given -- no trailing newline added."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


def main():
    line = check_entry(assemble_week(DAY_PARTS, WEEK_ORDER))
    write_entry(OUTPUT_PATH, line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
