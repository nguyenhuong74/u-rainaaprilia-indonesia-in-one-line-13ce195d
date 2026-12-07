#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Writes a single promotional line about Indonesia to /output/entry.txt.
Standard library only; the output is fully deterministic.
"""

import os

# The entry: one vivid line, written to sell Indonesia to someone who has
# never been there — a concrete dawn on Mount Batur, then breakfast below.
LINE = (
    "Climb Mount Batur before dawn, watch the sun spill gold over a sea of "
    "clouds, then come down to a warung where the nasi goreng still "
    "sizzles — Indonesia doesn't ask you to visit, it dares you to stay."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against the bounty gate: one non-blank line, 1-280 chars."""
    if not isinstance(line, str):
        raise TypeError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    return line


def main():
    line = validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print("Wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
