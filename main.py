#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Just one more: 11 lines to pad a string, 400 transitive strangers included. "
    "Writing it makes the bug mine; installing it makes it a community tragedy."
)


def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
