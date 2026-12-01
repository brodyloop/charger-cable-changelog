#!/usr/bin/env python3
"""Release Notes From Real Life entry: writes one changelog line to /output/entry.txt."""

import os

LINE = "v1.0.3 — Charger cable now works only at a 37° angle. Hold still. Do not breathe."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 160 characters, not only white space.
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise ValueError(f"entry line must be 1-160 non-blank chars, got {len(LINE)}")
    # Create the output directory if missing; never delete /output or its contents.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be the line, byte for byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt does not match the line")


if __name__ == "__main__":
    main()
