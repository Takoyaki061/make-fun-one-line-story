#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character (the locksmith), a turn (forty years locked out of one drawer,
then paying a kid to open it), and an ending that lands (the drawer holds
his own adoption papers — the man who could open anything was locked out
of his own origin). Stdlib only, deterministic.
"""

import os

LINE = (
    "The locksmith who could open anything spent forty years unable to "
    "pick the one drawer in his late mother's desk, until he finally paid "
    "a neighbor's kid five dollars to jiggle it open and found his own "
    "adoption papers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
