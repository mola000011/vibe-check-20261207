#!/usr/bin/env python3
"""The Pinned TODO — the vibe of my own codebase, in one line.

Writes the single-sentence entry to /output/entry.txt.
Stdlib only.
"""
import os

LINE = (
    "My codebase gives off the vibe of a group chat where everyone renamed "
    "the same variable, nobody read the thread, and the pinned message is "
    "a TODO from March."
)


def main():
    # Gate: one line, 1-199 characters, single sentence, no newline.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
