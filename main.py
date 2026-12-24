#!/usr/bin/env python3
"""Write Santa's one-line excuse for the wrong gift to the output file.

Entry for the make.fun competition "Santa's Funniest Excuse for the
Wrong Gift": one funny line in English, in Santa's own flustered
voice, explaining how the wrong present ended up under the tree.
"""

import os
from pathlib import Path

TITLE = "Dad Got the Bear"

LINE = (
    "Ho-ho-oops, kiddo: your dad asked for hair, you asked for a bear, "
    "and one eggnog too many means he's cuddling it while you unwrap "
    "conditioner."
)


def validate(line: str) -> None:
    """Check the competition gate: one UTF-8 line of 1 to 200 characters."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, must be 1-200")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"{TITLE} ({len(LINE)} characters)")
    print(LINE)


if __name__ == "__main__":
    main()
