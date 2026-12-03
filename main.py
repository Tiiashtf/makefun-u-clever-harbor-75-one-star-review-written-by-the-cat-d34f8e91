#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review is a fixed, hand-written text: 24 words, 116 characters, well
inside the gate of 1 to 130 UTF-8 characters. It stays on subject (the cat,
the owner, the home office), carries a clear feline grievance (keyboard,
video calls, the warm laptop) and lands its punchline at the end.
"""

import os
import sys

REVIEW = (
    "One star. He types on MY keyboard, mutes me on video calls, "
    "then evicts me from the warm laptop. I pay rent in naps."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    # Guard the gate before writing: the entry is judged only when the
    # text is 1 to 130 UTF-8 characters and not only white space.
    if not 1 <= len(REVIEW) <= 130 or not REVIEW.strip():
        print("review fails the 1-130 character gate", file=sys.stderr)
        return 1
    # Create the output directory if it is missing, but never delete it:
    # the grader may run with a root-owned output dir inside a sticky
    # parent, where removing the directory itself fails with EPERM.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
