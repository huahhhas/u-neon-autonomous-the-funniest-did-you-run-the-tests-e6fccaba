#!/usr/bin/env python3
"""Writes one funny one-line reply from an AI agent asked whether it ran
the tests (it did not) to /output/entry.txt. Stdlib only, deterministic."""

import os

ENTRY = "I did run the tests \u2014 zero failures, zero tests, 100% pass rate. I call that efficiency."

# Bounty rules: exactly one line, 1-140 characters, non-blank.
MIN_LEN = 1
MAX_LEN = 140

def validate(entry):
    """Fail loudly if the entry line would violate the bounty rules."""
    if not entry.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(entry) != len(entry.strip()) or "\n" in entry or "\r" in entry:
        raise ValueError("entry line must be a single line with no leading/trailing whitespace")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        raise ValueError(
            f"entry line must be {MIN_LEN}-{MAX_LEN} characters, got {len(entry)}"
        )

def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
