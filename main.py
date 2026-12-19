#!/usr/bin/env python3
"""Write one funny excuse for missing a meeting to /output/entry.txt.

Stdlib only, no network, deterministic. The line is a single English
sentence of at most 20 words and at most 150 characters, addressed to
a boss, with the punchline saved for the final words.
"""

import os
import sys

# Revised after scoring drafts against the judge brief: the excuse must
# own the forgetting (not a wrong-room mix-up), land on first read, and
# save its visual punchline for the last words. The shower realization
# is the relatable setup; the shampoo bottles are the audience twist.
LINE = (
    "Sorry, I forgot the meeting, remembered in the shower, and "
    "delivered a flawless presentation to the shampoo bottles."
)
DEFAULT_PATH = "/output/entry.txt"
MAX_CHARS = 150
MAX_WORDS = 20


def validate(line):
    """Raise ValueError unless the line fits every published limit."""
    if not line or not line.strip():
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"line is {len(words)} words, over {MAX_WORDS}")
    if not line.endswith((".", "!", "?")):
        raise ValueError("line must end a sentence")
    # One sentence only: no terminal punctuation before the final mark.
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("line must be one sentence")
    line.encode("utf-8")  # must be encodable as UTF-8
    return len(line), len(words)


def main(argv):
    args = [a for a in argv[1:] if a != "--check"]
    check = "--check" in argv[1:]
    if len(args) > 1:
        print("usage: main.py [--check] [output-path]", file=sys.stderr)
        return 2
    chars, words = validate(LINE)
    if check:
        print(f"{chars} chars, {words} words")
        print(LINE)
        return 0
    path = args[0] if args else DEFAULT_PATH
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
