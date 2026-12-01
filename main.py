#!/usr/bin/env python3
"""Placard from 3026 — make.fun bounty u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.

Writes one museum wall card (one sentence) to /output/entry.txt
(or to the path given as the first argument, for local testing).

Gate: UTF-8 text of 1-280 characters, not only whitespace.
"""

import os
import sys

# REVISED (one revision round): tightened to curatorial voice — "bearing"
# for "of", "lived chiefly between sofa cushions" for "spent most of its
# life lost between sofa cushions" (9 words cut, drier, still the same joke:
# fifty buttons, four used, blamed on every member of the family).
ENTRY = (
    "Television remote control, 2026: a plastic slab bearing fifty buttons, "
    "of which households used four, that lived chiefly between sofa "
    "cushions and was blamed, in turn, on every member of the family."
)


def validate(text: str) -> None:
    """Mirror the competition gate plus the brief's one-sentence shape."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, over the 280-char gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    # Exactly one sentence: one terminal full stop at the very end.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main() -> None:
    validate(ENTRY)
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    written = open(out_path, encoding="utf-8").read()
    if written != ENTRY:
        raise ValueError("written entry differs from ENTRY")
    validate(written)


if __name__ == "__main__":
    main()
