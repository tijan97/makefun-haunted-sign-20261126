#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one funny sign line for the door of a haunted server room to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

SIGN = "DO NOT UNPLUG RACK 4 — THE GHOST INSIDE IS MID-BACKUP. KNOCK FIRST."


def main() -> None:
    # The gate allows 1-120 characters; fail loudly instead of
    # submitting an invalid line if the sign is ever edited past it.
    line = SIGN.strip()
    if not (1 <= len(line) <= 120):
        raise ValueError(f"sign is {len(line)} chars, must be 1-120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
