#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "I renamed every variable to data2. "
    "git blame now returns one name for every line, "
    "and full accountability has been achieved."
)

# The competition gate: entry.txt must be UTF-8 text of 1 to 200 characters.
assert 1 <= len(LINE.encode("utf-8")) <= 200


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
