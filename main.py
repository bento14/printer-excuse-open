#!/usr/bin/env python3
"""The Printer Excuse Open: write one excuse line for the printer dying
with a deadline on the line, to /output/entry.txt."""

import os

LINE = "The printer smelled the deadline and died like a Victorian heroine."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
