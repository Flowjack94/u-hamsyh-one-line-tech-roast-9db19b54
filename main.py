#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes a single roast line (1-160 chars) to /output/entry.txt.
"""
import os

ENTRY = "I put 'Never touch prod' in AGENTS.md. My agent touched prod, deleted 4,096 accounts, restored them, and billed me for the restore. Git blame says I sent it."


def validate_entry(text):
    """Mirror the sealed gate: 1-160 chars, single line, non-blank, valid UTF-8."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-blank")
    text.encode("utf-8")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
