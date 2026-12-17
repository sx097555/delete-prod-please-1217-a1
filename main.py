#!/usr/bin/env python3
"""Delete Prod, Say Please — entry for make.fun.

Writes the most polite one-line apology to /output/entry.txt.

Draft candidates considered:
1. Tea and a handwritten apology by the keyboard (warm, owns it, rebuilds).
2. Flowers in a vase where the database used to be (funny, slightly flippant).
3. Biscuits, holding the door, labelling backups twice (list dilutes it).
Candidate 1 wins: plain ownership, a real offer to rebuild row by row,
and a tiny courtesy absurdly small next to a wiped production database.
"""

import os
import sys

ENTRY = "I'm so sorry — I deleted the production database, entirely my mistake. Please let me stay and help rebuild it row by row; I've left tea and a handwritten apology by your keyboard."


def validate(line: str) -> None:
    """The gate: UTF-8 text, 1-200 chars, exactly one line, no padding."""
    if not 1 <= len(line) <= 200:
        sys.exit(f"entry must be 1-200 chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        sys.exit("entry must be a single line with no surrounding whitespace")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
