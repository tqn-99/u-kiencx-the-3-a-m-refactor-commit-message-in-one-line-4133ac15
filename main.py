#!/usr/bin/env python3
"""Entry u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15 — The 3 A.M. Refactor Commit Message, in One Line.
Writes the entry text to /output/entry.txt using only the standard library; output is deterministic.
"""
import os

TEXT = '3:04 a.m.: replaced the date parser nobody asked me to touch, deleted 214 tests that fought with it, and the build has never been happier.'
MAX_CHARS = 160
ONE_LINE = True

def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if ONE_LINE and ("\n" in text or "\r" in text):
        raise SystemExit("entry must be exactly one line")

def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
