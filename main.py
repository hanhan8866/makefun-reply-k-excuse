#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes the single one-line excuse to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

LINE = "I replied \"k\" to your three paragraphs because I didn't want to interrupt."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space. Refuse to write an entry that would be invalid.
if not (1 <= len(LINE) <= 280 and LINE.strip()):
    raise SystemExit("entry line fails the 1-280 character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
