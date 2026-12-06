#!/usr/bin/env python3
"""Write one 2027 chaos forecast line to /output/entry.txt.

The line is built around one photographable scene rather than a run of
abstractions: a supermarket queue, two concrete prices, milk repriced
while a shopper is holding it, and the sentence a parent says out loud
when the total stops working.
"""

from pathlib import Path

ENTRY = (
    "Late 2027: bread hits $9, the clerk reprices milk mid-queue "
    "in your hand, and a dad whispers, 'Put the $18 cheese back, champ.'"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
