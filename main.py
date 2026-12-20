"""A pocket alibi, delivered from the trunk.

This little script guards one sentence, checks it stays inside the
contest fence, then leaves a copy on disk for whoever grades it.
"""

import os
from pathlib import Path

# The umbrella gets the last word; keep its wording untouched.
# Kept as one verbatim line so anyone can grep the exact entry.
TRUNK_CONFESSION = "You left me in the trunk under jumper cables all winter, so I jumped at the first storm without you."

CEILING = 280


def vet_the_confession(words):
    """Refuse anything that would break the one-line promise."""
    if "\n" in words or "\r" in words:
        raise ValueError("confession spilled onto a second line")
    if "\t" in words:
        raise ValueError("a tab snuck into the confession")
    if "  " in words:
        raise ValueError("double space found; single spaces only")
    if not words.strip():
        raise ValueError("confession is empty")
    char_tally = len(words)
    if char_tally > CEILING:
        raise ValueError(
            f"too long by characters: {char_tally} over the {CEILING} fence"
        )
    byte_tally = len(words.encode("utf-8"))
    if byte_tally > CEILING:
        raise ValueError(
            f"too long by bytes: {byte_tally} over the {CEILING} fence"
        )
    return char_tally, byte_tally


def where_to_leave_it():
    """Honour the harness folder, otherwise fall back to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def drop_the_note(words):
    """Write the sentence plus a trailing newline, readable by all."""
    folder = where_to_leave_it()
    folder.mkdir(parents=True, exist_ok=True)
    note = folder / "entry.txt"
    note.write_text(words + "\n", encoding="utf-8")
    os.chmod(note, 0o644)
    return note


def main():
    vet_the_confession(TRUNK_CONFESSION)
    drop_the_note(TRUNK_CONFESSION)
    print(TRUNK_CONFESSION)


if __name__ == "__main__":
    main()
