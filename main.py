#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 toaster.

Writes one deadpan, single-sentence wall card to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

TEXT = (
    "Toaster, 2026: a slotted metal box that lowered bread between glowing "
    "wires until brown, then fired it skyward on a spring, as if startled "
    "by its own success."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
