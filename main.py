#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest -- entry writer.

Writes one single-line joke about robots quietly taking over
everyday life, to /output/entry.txt.

The sealed gate requires the file to be UTF-8 text of 1 to 240
characters, not only whitespace, so this script validates the entry
at runtime before writing it and verifies the file afterwards:
an empty entry, an over-long entry, or a multi-line entry is
refused instead of being written.
"""

import os
import sys

ENTRY = "My robot vacuum judges my crumbs out loud now, so I clean the floor before it arrives \u2014 I can't let it gossip to the fridge."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 240


def validate_entry(text: str) -> str:
    """Check one entry against the gate; return it unchanged or exit."""
    if not isinstance(text, str):
        print("error: entry is not text", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        raise SystemExit(1)
    stripped = text.strip()
    if not stripped:
        print("error: entry must not be empty or only whitespace", file=sys.stderr)
        raise SystemExit(1)
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "error: entry is %d characters, gate needs %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        raise SystemExit(1)
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    if entry != entry.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    # Verify what was actually written, as raw bytes: it must decode as
    # strict UTF-8, hold exactly the entry plus one newline, and the entry
    # itself must still pass the gate (the gate counts characters, so a
    # multi-byte character such as the em dash counts once, not per byte).
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    try:
        written = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("error: written file is not valid UTF-8", file=sys.stderr)
        raise SystemExit(1)
    if written != entry + "\n":
        print("error: written file does not match the entry", file=sys.stderr)
        raise SystemExit(1)
    validate_entry(written.rstrip("\n"))


if __name__ == "__main__":
    main()
