#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os
from pathlib import Path

# Formal register ("Dear Management", "effective after breakfast") played
# straight against three concrete grievances a cat owner recognises at
# once: the 6 a.m. shift, stale food, and the closed bedroom door. The
# lone "pspsps" as nine years' recognition is the deadpan sting.
ENTRY = (
    "Dear Management, I resign effective after breakfast: nine years of "
    "6 a.m. service earned one 'pspsps,' stale kibble, and a closed "
    "bedroom door."
)

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def validate(text: str) -> None:
    """Enforce the gate (1-200 UTF-8 chars) and the brief (<=25 words)."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be exactly one line plus a newline")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    text = ENTRY + "\n"
    validate(text)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "entry.txt"
    path.write_text(text, encoding="utf-8", newline="\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass  # best effort: the scorer may own the output directory


if __name__ == "__main__":
    main()
