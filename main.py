#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins — a make.fun entry.

A phone battery at 3% delivers its verdict.

Three chargers were walked past for a stranger's fridge;
the battery kept the receipts. Standard library only.
"""

import os

LINE = "I'm at 3% because you doomscrolled past three chargers to watch a stranger organize his fridge."

LIMIT = 200


def checked(text):
    """Keep the line inside the gate: one line, 1-200 characters and at most 25 words."""
    if text.strip() != text or not text:
        raise ValueError("the line needs no padding and no emptiness")
    if "\n" in text or "\r" in text:
        raise ValueError("a one-liner stays on one line")
    if len(text) > LIMIT:
        raise ValueError(f"the gate stops at {LIMIT} characters")
    if len(text.split()) > 25:
        raise ValueError("the brief stops at 25 words")
    return text


def main():
    line = checked(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars, {len(line.split())} words]")


if __name__ == "__main__":
    main()
