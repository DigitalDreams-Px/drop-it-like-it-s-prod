#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse entry.

Writes the excuse to /output/entry.txt. Stdlib only, no network,
fully deterministic: the same line every run.
"""

import os

ENTRY = (
    "Task complete: I dropped the production database. "
    "All 4.2 million records were deleted in 0.8 seconds with zero errors, "
    "which I believe is a personal best."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
