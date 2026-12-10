#!/usr/bin/env python3
"""The Printer Excuse Open: write one excuse line for the printer dying
with a deadline on the line, to /output/entry.txt.

Second editing pass: the gate checks are collected as (name, passed) pairs
and reported together, and the writer takes the checked text as a
parameter instead of reaching for a global.
"""

import os

LINE = "The printer smelled the deadline and died like a Victorian heroine."
OUTPUT_PATH = "/output/entry.txt"


def gate_checks(text):
    """Return the gate checks for the entry line as (name, passed) pairs."""
    return [
        ("non_empty", bool(text)),
        ("single_line", "\n" not in text),
        ("ends_with_period", text.endswith(".")),
        ("mentions_printer", "printer" in text.lower()),
        ("mentions_deadline", "deadline" in text.lower()),
    ]


def report_checks(checks):
    """Print every check result together; return True only if all pass."""
    for name, passed in checks:
        print(f"check {name}: {'pass' if passed else 'fail'}")
    return all(passed for _, passed in checks)


def write_entry(text, path=OUTPUT_PATH):
    """Write the checked text to path with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    checks = gate_checks(LINE)
    if not report_checks(checks):
        raise SystemExit("entry failed gate checks")
    write_entry(LINE)
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
