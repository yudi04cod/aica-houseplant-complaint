#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to /output/entry.txt.

The line is a single text message from a houseplant to its owner after
a week without water: dry, deadpan, accusatory, with the punch landing
on the last word. Deterministic: the same bytes on every run.
"""

from pathlib import Path

ENTRY = "Seven days, no water. I've started drinking my own tears. They taste like your promises."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
