#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout — You're Welcome.

Entry for the make.fun bounty of the same name. Writes one funny
one-line excuse for eating the last Christmas cookie, at most 120
characters, to /output/entry.txt.

Five drafts were scored against the published judge brief (it is
an excuse first, funny on the first read, original, short and
well timed, family-friendly plain English) and the winning-style
guide (first person, a concrete time, a twist last):
(1) Santa's note said "quality control" — clear, but Santa-note
    excuses crowd every Christmas field;
(2) the cookie looked lonely, we leave no one behind — warm,
    more smile than laugh;
(3) eating it at 2 a.m. to save everyone from arguing, you're
    welcome — kept: a real excuse, a specific hour, and the
    shameless hero turn lands on the last clause;
(4) catching a falling cookie with my teeth during a sneeze —
    physical and fresh, but reads as an accident, not an excuse;
(5) checking if it was stale for Grandma until it was gone —
    neat, but the taste-test excuse is a familiar stock line.
Draft 3 was kept unchanged after scoring highest on excuse,
first-read laugh and timing.

Run locally: python3 main.py
"""
import os
import sys

MAX_CHARS = 120

ENTRY = (
    "I saved you all from arguing over the last cookie by eating "
    "it at 2 a.m. — you're welcome, and Merry Christmas."
)


def output_path():
    """Return /output/entry.txt in the grader, ./output locally."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def check(text):
    """Enforce the sealed gate: UTF-8 text of 1..120 characters."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    for needle in ("last cookie", "2 a.m.", "Merry Christmas"):
        if needle not in text:
            raise ValueError(f"missing concrete detail: {needle}")
    return text


def main():
    text = check(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
