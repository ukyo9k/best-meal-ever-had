#!/usr/bin/env python3
"""The Best Meal You Ever Had — one sentence about the best meal ever had.

Writes a single sentence (1-200 characters) to /output/entry.txt.
Python 3, standard library only.
"""

import os
import sys

SENTENCE = (
    "At a Yogyakarta warung, my grandmother's gudeg, jackfruit stewed dark "
    "and sweet in coconut milk, steamed beside warm rice, and I scraped the "
    "banana leaf clean, already missing the first spoonful."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = SENTENCE.strip()

    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: entry is {len(text)} characters, over the 200 limit",
              file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")

    # Verify the file round-trips as valid UTF-8 and holds the same sentence.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        if fh.read().strip() != text:
            print("error: written entry does not match", file=sys.stderr)
            return 1

    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
