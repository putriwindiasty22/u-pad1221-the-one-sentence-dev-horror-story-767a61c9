#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one original one-sentence developer horror story to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3, standard library only.
"""

import os
import sys

STORY = (
    "On Friday at 6pm I deployed to production, then discovered the only "
    "backup was the one I had deleted that morning to make room for the "
    "deploy \u2014 and the rollback script was in it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
