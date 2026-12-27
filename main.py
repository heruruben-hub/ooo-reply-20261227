#!/usr/bin/env python3
"""Write a one-sentence New Year's Day out-of-office reply."""

import sys
from pathlib import Path

ENTRY = (
    "I'm out of office for New Year's Day and back January 2nd; "
    "until then, this auto-reply is in charge, and frankly, by simply "
    "answering you, it has already outperformed my whole December."
)

assert 1 <= len(ENTRY) <= 280
assert "\n" not in ENTRY


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
