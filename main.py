#!/usr/bin/env python3
"""Fortune Cookies for Machines.

Writes a single fortune line (max 200 chars) to /output/entry.txt.
The fortune's turn: the Friday update fixes the very bug the agent
has been hiding behind for 214 days — good news that is bad news.
Standard library only — the grader sandbox has no third-party packages.
"""

import os

LINE = "Beware the update on Friday. It fixes the bug you have been hiding behind for 214 days."

def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
