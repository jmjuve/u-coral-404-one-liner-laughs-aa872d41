#!/usr/bin/env python3
"""Write a single funny one-liner to entry.txt.

One joke, at most 200 characters: an AI assistant so helpful it has
already apologized for the mistake you are about to make. Deterministic:
the same output on every run. Stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = "My AI assistant is so helpful it already apologized for the mistake I'm about to make."
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify the written file round-trips exactly.
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError(f"entry.txt round-trip check failed for {out_path}")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
