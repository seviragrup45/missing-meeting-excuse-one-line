#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Excuse for Missing a Meeting.

Writes one English sentence, at most 20 words, that an employee could
actually say to their boss after completely forgetting an important
meeting.

The joke: everyone has texted "almost there" from home. Here the
confession lands in two beats — the couch first, then the colder
evidence, yesterday's shirt, as the last word.
"""
import os
import sys

PARTS = [
    'Sorry, Priya texted "where are you?" at 9:47',
    'and I answered "almost there" from my couch',
    "in yesterday's shirt.",
]

ENTRY = " ".join(PARTS)


def validate(text):
    """Gate: 1-150 characters, at most 20 words, one sentence."""
    if not text or text.isspace():
        sys.exit("entry is empty")
    if not 1 <= len(text) <= 150:
        sys.exit(f"entry length {len(text)} out of range 1-150")
    if len(text.split()) > 20:
        sys.exit(f"entry has {len(text.split())} words, over 20")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
