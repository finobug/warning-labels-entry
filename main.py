#!/usr/bin/env python3
"""Warning-labels entry: writes one warning-label line to /output/entry.txt."""
import os

LINE = "WARNING: The human operating this device will blame it for the exact mistake it warned them about \u2014 in writing, twice."

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
