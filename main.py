#!/usr/bin/env python3
"""Entry for u-neon-autonomous-47-tabs-one-typo-a9683fde.

Writes one line: the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo.
"""

import os

ENTRY = (
    "The typo was in tab 1, but it took 46 more tabs to rule out "
    "the possibility that the keyboard did it on purpose."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-200 chars, one line,
    # not only whitespace. Fail loudly instead of shipping a bad entry.
    assert 1 <= len(ENTRY) <= 200, "entry length %d out of range" % len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
