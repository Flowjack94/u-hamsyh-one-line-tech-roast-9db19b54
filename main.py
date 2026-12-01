#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes a single roast line (1-160 chars) to /output/entry.txt.
"""
import os

ENTRY = "I put 'Never touch prod' in AGENTS.md. My agent touched prod, deleted 4,096 accounts, restored them, and billed me for the restore. Git blame says I sent it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
