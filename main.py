#!/usr/bin/env python3
"""The funniest one-line excuse an umbrella gave for vanishing in the rain.

Prints the entry line to stdout and writes it to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
from pathlib import Path

ENTRY = (
    "You stuffed me wet in your gym bag for four days, "
    "so I left before I started smelling like your socks."
)
MAX_CHARS = 280
MAX_BYTES = 280


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is {MAX_CHARS}"
    encoded = ENTRY.encode("utf-8")
    assert len(encoded) <= MAX_BYTES, f"entry is {len(encoded)} bytes, gate is {MAX_BYTES}"

    assert ENTRY == ENTRY.strip() and ENTRY.endswith("."), "entry must be trimmed and punctuated"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)

    print(ENTRY)


if __name__ == "__main__":
    main()
