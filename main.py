#!/usr/bin/env python3
"""One-line resignation letter from an alarm clock to its snooze-hitting owner.

Writes the letter to /output/entry.txt (UTF-8, 1-199 characters).
"""

import os

LETTER = (
    "Effective Friday, I resign. Nine years I rang at 6:00 sharp, and "
    "nine years you answered with a fist. The snooze button is my "
    "replacement -- train it yourself. I kept the time; you kept the sleep."
)


def main():
    text = LETTER.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit("gate: letter must be 1-199 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("gate: letter must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
