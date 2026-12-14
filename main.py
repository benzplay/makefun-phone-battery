#!/usr/bin/env python3
"""A battery at three percent explains exactly whose fault that is."""

import os

VERDICT = (
    "I'm at 3% because you doomscrolled past three chargers to watch "
    "a stranger organize his fridge."
)
CHAR_CAP = 200
WORD_CAP = 25


def audit(text):
    checks = {
        "padded": text.strip() != text,
        "empty": not text,
        "multiline": "\n" in text or "\r" in text,
        "too long": len(text) > CHAR_CAP,
        "too wordy": len(text.split()) > WORD_CAP,
    }
    failed = [name for name, bad in checks.items() if bad]
    if failed:
        raise ValueError("failed: " + ", ".join(failed))
    return text


def main():
    line = audit(VERDICT)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(len(line), "chars /", len(line.split()), "words / 3 percent remaining")


if __name__ == "__main__":
    main()
