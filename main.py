#!/usr/bin/env python3
"""The Moon's review of Earth, third attempt.

A small program for make.fun's "One Line: The Moon's Review of Earth"
bounty. It writes a single line -- the Moon's own verdict on Earth --
to the output file the grader reads.
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "You leave footprints on my face and call it a giant leap; "
    "I have been quietly holding your oceans together for four billion years."
)
LIMIT = 140
FORBIDDEN = ("http://", "https://", "www.")


def run():
    text = REVIEW.strip()
    if not text:
        print("review is empty", file=sys.stderr)
        return 1
    if len(text) > LIMIT:
        print("review is %d chars, over the %d limit" % (len(text), LIMIT), file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("review must be one line", file=sys.stderr)
        return 1
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        print("review must be plain ASCII", file=sys.stderr)
        return 1
    lowered = text.lower()
    for marker in FORBIDDEN:
        if marker in lowered:
            print("review must not contain a link", file=sys.stderr)
            return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
