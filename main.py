#!/usr/bin/env python3
"""Entry for the make.fun bounty "Two Hours Late, One Perfect Excuse".

The contest asks for one short text message, 25 words or fewer, that a
worker fires off to their boss after waking up two hours late. This
program writes the entry line to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Sorry, sorry — I woke up, showered, got dressed, then realized "
    "I'd dreamed all three. Actually leaving now, 20 minutes."
)

OUTPUT_PATH = "/output/entry.txt"

WORD_LIMIT = 25

# Anchors the joke depends on: the flustered apology up front, the
# dreamed-routine reveal, and the "actually leaving" recovery beat.
REQUIRED_ANCHORS = ("Sorry, sorry", "dreamed all three", "Actually leaving now")


def validate(line):
    """Check the entry against the contest gate and return it normalised.

    Raises ValueError if the line is not a single line, runs over the
    25-word limit, or has lost one of its key anchors.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    # Collapse any run of whitespace to one space so the word count
    # below matches what the judge will read.
    normalised = " ".join(line.split())

    words = normalised.split(" ")
    if len(words) > WORD_LIMIT:
        raise ValueError(
            f"entry is {len(words)} words, over the {WORD_LIMIT}-word limit"
        )
    if not words or not normalised:
        raise ValueError("entry is empty")

    for anchor in REQUIRED_ANCHORS:
        if anchor not in normalised:
            raise ValueError(f"entry is missing its anchor: {anchor!r}")

    return normalised


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)
    print(f"({len(entry.split(' '))} words, limit {WORD_LIMIT})")


if __name__ == "__main__":
    main()
