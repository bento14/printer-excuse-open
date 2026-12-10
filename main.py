#!/usr/bin/env python3
"""The Printer Excuse Open (v2): write one excuse line for the printer
dying with a deadline on the line, to /output/entry.txt.

v2 line: "The printer saw the deadline and made a lifestyle choice."
The joke turns on a reframe: the printer does not break, it quits on
purpose, like someone announcing a wellness decision. One spoken
sentence, no setup, no second beat, no stock jam/toner/error-code line.

Second editing pass: validation moved into the Entry class itself
(validate-on-construction, raising on the first failing rule), and the
writer takes the Entry object instead of a bare string.
"""

import os
from dataclasses import dataclass

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

LINE = "The printer saw the deadline and made a lifestyle choice."


@dataclass(frozen=True)
class Entry:
    """One excuse line plus where it goes; invalid lines cannot exist."""

    text: str
    path: str = OUTPUT_PATH

    def __post_init__(self):
        if not self.text or not self.text.strip():
            raise ValueError("entry must not be empty")
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("entry must be a single line")
        if len(self.text) > MAX_CHARS:
            raise ValueError(f"entry must be at most {MAX_CHARS} chars")
        if "printer" not in self.text.lower():
            raise ValueError("entry must mention the printer")
        if "deadline" not in self.text.lower():
            raise ValueError("entry must mention the deadline")


def emit(entry):
    """Write a validated entry to its path; return the byte count.

    Reads the file back and refuses to report success unless the bytes
    on disk are exactly the entry text.
    """
    os.makedirs(os.path.dirname(entry.path), exist_ok=True)
    data = entry.text.encode("utf-8")
    with open(entry.path, "wb") as f:
        f.write(data)
    with open(entry.path, "rb") as f:
        if f.read() != data:
            raise IOError(f"read-back mismatch on {entry.path}")
    return len(data)


def build_entry():
    """Construct the v2 entry from the line constant (validates it)."""
    return Entry(LINE)


def main():
    entry = build_entry()
    size = emit(entry)
    print(f"wrote {size} bytes ({len(entry.text)} chars) to {entry.path}")


if __name__ == "__main__":
    main()
