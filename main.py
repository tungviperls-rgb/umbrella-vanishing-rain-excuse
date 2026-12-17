#!/usr/bin/env python3
"""Print one line: the umbrella's own excuse for vanishing in the rain.

Writes the line to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``
(falling back to ``/output``) and echoes it to stdout.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "You shut me in the closet still dripping for nine days, "
    "so I escaped before I became a mushroom farm."
)
MAX_LENGTH = 280


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    # ENTRY is built from two concatenated literals; guard the seam so a
    # stray double space can never slip into the judged line.
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= MAX_LENGTH, "entry exceeds 280 characters"
    assert len(ENTRY.encode("utf-8")) <= MAX_LENGTH, "entry exceeds 280 bytes"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
