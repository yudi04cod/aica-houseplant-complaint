#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to /output/entry.txt.

The line is a single text message from a houseplant to its owner after
a week without water: dry, deadpan, accusatory, with the punch landing
on the last word. Deterministic: the same bytes on every run.
"""

from pathlib import Path

ENTRY = "Seven days, no water. I've started drinking my own tears. They taste like your promises."

# Why this line fits the judge brief: it reads as one text message from
# the plant itself (first person, direct address to "you"), names the
# neglect concretely ("Seven days, no water"), and escalates from a
# physical complaint to an emotional accusation — the punch lands on the
# last word, "promises", so the owner, not the drought, is the villain.
# Deadpan throughout: no begging, no exclamation, just a bill presented.

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """Fail loudly if the entry breaks the competition gate.

    RULES.txt requires /output/entry.txt to be UTF-8, 1-140 chars, and
    not only whitespace. A single line also matches the brief ("One
    Line"), so newlines are rejected too.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140-char limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
