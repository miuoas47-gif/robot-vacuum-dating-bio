#!/usr/bin/env python3
"""Robot vacuum dating bio entry.

Reads the bio from bio.txt shipped next to this file and writes it,
byte-for-byte, to the grader's output directory as entry.txt.
Deterministic: no randomness, no network, no clock, no environment
dependence beyond the output directory.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    bio_path = os.path.join(here, "bio.txt")
    with open(bio_path, "r", encoding="utf-8") as f:
        bio = f.read()
    # Normalise to exactly one trailing newline so the output is stable
    # no matter how an editor saved bio.txt.
    bio = bio.rstrip("\n") + "\n"

    out_path = os.environ.get("ENTRY_OUTPUT")
    if not out_path:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(bio)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
