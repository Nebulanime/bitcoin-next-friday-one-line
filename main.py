#!/usr/bin/env python3
"""Write the calibrated make.fun bounty entry.

The bounty accepts a single line of at most 160 characters. The entry text
lives next to its validation logic so the generated artifact stays
reproducible.
"""

import os


OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 160

# Final calibrated entry: 139 characters, one line, no trailing newline.
ENTRY_TEXT = (
    "BTC closes Friday, Dec 18 at $49,284: thin weekend liquidity plus "
    "shorts crowded under $48,000 should force covering into the weekly close."
)


def validate_entry(text):
    """Raise if text is not eligible for the bounty.

    The entry must be a non-empty string, a single line, and no longer than
    MAX_CHARS characters.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")


def write_entry(text=ENTRY_TEXT, output_dir=OUTPUT_DIR):
    """Validate text and write entry.txt without a trailing newline.

    Returns the absolute path of the written file.
    """
    validate_entry(text)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(text)
    return path


def main():
    """Write the submission to its absolute output path."""
    write_entry(output_dir=OUTPUT_DIR)


if __name__ == "__main__":
    main()
