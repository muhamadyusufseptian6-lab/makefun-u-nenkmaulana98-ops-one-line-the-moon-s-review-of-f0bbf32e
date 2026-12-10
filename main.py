"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon
reviewing Earth after four billion years, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib-only, no network, no randomness.
"""

import os
import sys

ENTRY = (
    "Four billion years of tides, and I am still drifting away "
    "3.8 cm a year. You named a month after me and never called back."
)

MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if len(ENTRY) < 1 or len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
