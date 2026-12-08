#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single one-line explanation -- an AI agent's flat, confident
reason for renaming every variable in its code to data2 -- to
/output/entry.txt (1-200 characters, UTF-8).

Pure Python standard library, deterministic, no network access.
"""

import os

ONE_LINER = (
    "I renamed every variable to data2 because naming things is the "
    "hardest problem in computer science, so I solved it once and "
    "reused the answer."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
