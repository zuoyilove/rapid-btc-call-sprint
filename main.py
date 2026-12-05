#!/usr/bin/env python3
"""Rapid BTC Call Sprint (make.fun u-anii-rapid-btc-call-sprint-5befcdb8).

Writes one committed, single-sentence Bitcoin call to /output/entry.txt.
Gate (RULES.txt): UTF-8 text, 1-160 characters, not only whitespace.
Deterministic: the entry text is a fixed constant; no network, no clock,
no randomness. Local runs may redirect the output with OUTPUT_PATH.
"""

import os
import sys

ENTRY = (
    "Bitcoin retests $46,000 by Sunday, then fails: "
    "the $42,750 flush was panic, not a base, and the bounce "
    "is short-covering, so the breakdown level is resistance."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def check_entry(text: str) -> None:
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry length {len(text)} outside 1-160 characters")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    check_entry(ENTRY)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
