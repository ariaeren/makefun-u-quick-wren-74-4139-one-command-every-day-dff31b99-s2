"""One Command, Every Day: write the single-line entry to /output/entry.txt.

The line names one real terminal command a working developer reaches for all day and
the exact moment it saves them a slow manual step. The program is deterministic, reads
no files and calls no network: it writes the gate-valid text (1..200 chars, not only
whitespace) and exits 0.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "pytest --lf -x when a test goes red: that's not a 6-minute rerun, "
    "that's 8 seconds — only the failed tests rerun, 12 times a day."
)


def entry_text() -> str:
    """Return the entry, refusing to write text the sealed gate would reject."""
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError(f"entry must be 1..{MAX_CHARS} non-space chars, got {len(text)}")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()