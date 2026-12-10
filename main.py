#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun entry (program/v1, python3.13).

Angle: the prophecy that repeats itself. Of all the lines a mother says
on loop, the one that outlives them all is the one that predicts its own
return: she tells her child that one day, as a mother, the child will
finally understand - and the proof will be the moment the child catches
herself saying this very line to her own child. It is the most repeated
line because every generation repeats it, word for word, to the next.

The program writes exactly one line (under 200 characters, no list, no
paragraph) to <MAKEFUN_OUTPUT_DIR>/entry.txt using only the standard
library. It reads nothing, needs no network, and is fully deterministic.
"""

import os

LINE = (
    "One day, when you're a mother yourself, you'll understand \u2014 "
    "and you'll catch yourself saying this very line to your own child."
)

MAX_CHARS = 200


def validate_line(line: str) -> None:
    """Guard the competition's shape rules before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")


def main() -> None:
    validate_line(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
