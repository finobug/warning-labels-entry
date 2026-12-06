#!/usr/bin/env python3
"""Machine-Written Warning Labels entry.

Writes exactly one warning-label line to /output/entry.txt.

Before writing, the program validates the competition gate itself
(kit RULES.txt): the text must be UTF-8, 1-200 characters long, and not
only whitespace. If the gate fails it exits non-zero with a clear
message on stderr instead of writing an invalid entry.
"""
import os
import sys

LINE = "WARNING: The human operating this device will blame it for the exact mistake it warned them about \u2014 in writing, twice."

MIN_LEN = 1
MAX_LEN = 200


def validate(text):
    """Check the entry gate; return an error string, or None if valid."""
    if not isinstance(text, str):
        return "entry is not a string"
    if not text.strip():
        return "entry is empty or only whitespace"
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        return f"entry length {len(text)} is outside {MIN_LEN}-{MAX_LEN} chars"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not valid UTF-8: {exc}"
    return None


def main():
    error = validate(LINE)
    if error is not None:
        print(f"entry gate failed: {error}", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
