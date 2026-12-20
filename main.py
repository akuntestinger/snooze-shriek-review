#!/usr/bin/env python3
"""Write a one-line alarm clock review to the make.fun output file.

The review is a single line of at most 140 characters (the five rating
stars count toward that limit) and is written as UTF-8 with one trailing
newline to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default
``/output``).
"""

import os
from pathlib import Path

ENTRY = (
    "★★★★★ Flawless 6:30 shriek: my eyes open, my soul files a complaint, "
    "and the snooze button offers a nine-minute settlement."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
