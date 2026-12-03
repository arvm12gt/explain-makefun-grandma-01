#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun entry.

Writes one short explanation (278 characters) to /output/entry.txt.
Deterministic: the text is a fixed literal, no randomness, no I/O
besides the single output write.
"""

import os

ENTRY = (
    "Grandma, it's the county fair, but the entries are robot "
    "helpers people built: Mrs. Alvarez enters hers in contests, "
    "300 neighbours watch the judges score them in the open, and "
    "the best wins real money \u2014 even your prize jam would lose to "
    "a robot that stirs without ever tasting."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
