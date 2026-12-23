#!/usr/bin/env python3
"""Write the one-line late excuse for the make.fun bounty.

One funny English excuse for being late, at most 160 characters,
written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

# Five alarms, all too polite to go first: the snooze button won.
ENTRY = (
    "Sorry I'm late \u2014 I set five alarms, and all five politely "
    "let the snooze button make the first move."
)
MAX_CHARS = 160


def build_entry() -> str:
    """Validate the entry against the gate before writing it."""
    if "\n" in ENTRY:
        raise ValueError("the excuse must be one line")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("the entry must fit the 1-160 character gate")
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
