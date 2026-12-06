#!/usr/bin/env python3
"""Vibe Check — write one funny, specific sentence naming the vibe
a codebase gives off, to /output/entry.txt.

Python 3.13 stdlib only. No network. Deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "My codebase smells like a weekend script that escaped into production "
    "\u2014 one file, forty lines, and a 2021 comment still begging someone "
    "to refactor it before launch."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if line.count("\n") > 0:
        raise ValueError("entry must not contain a blank line")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    line = ENTRY.strip()
    validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(line, encoding="utf-8")
    os.chmod(out_file, 0o644)


if __name__ == "__main__":
    main()
