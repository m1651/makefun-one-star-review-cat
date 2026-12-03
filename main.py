#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review is a fixed, hand-written text: the competition judges the
words themselves, so the program's job is to deliver them exactly,
inside the 1-130 character gate, every run.
"""

import os
import sys

REVIEW = (
    "One star. My human works from home but ignores me for 'meetings.' "
    "I sat on his keyboard mid-call. He apologized to THEM, not me."
)

# The harness reads this path; an override exists only so the entry can
# be tested locally, where /output does not exist.
OUTPUT_PATH = os.environ.get("CAT_REVIEW_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = REVIEW.strip()
    if not text:
        print("error: review is empty", file=sys.stderr)
        return 1
    if len(text) > 130:
        print(
            f"error: review is {len(text)} chars, over the 130 cap",
            file=sys.stderr,
        )
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars, {len(text.split())} words, to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
