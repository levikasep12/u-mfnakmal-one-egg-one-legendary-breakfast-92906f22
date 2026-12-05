#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast.

Writes one line turning a single egg into a legendary breakfast,
to /output/entry.txt.

Legendary needs ceremony, not more ingredients: the egg is beaten
with chili and scallion, crisped in butter, laid over garlic rice,
and crowned with its own runny yolk. The closing word
"coronated" gives one humble egg a royal ending.

Deterministic: every run writes the same bytes. Standard library
only. The output path is absolute, so the program never depends on
the current working directory.
"""

import os

LINE = (
    "One egg, beaten with chili and scallion, crisped in butter "
    "over garlic rice with a runny yolk crown: breakfast, coronated."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "entry must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    # Read back: ship exactly the line reviewed here, nothing else.
    if open(OUTPUT_PATH, encoding="utf-8").read() != line + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(line)


if __name__ == "__main__":
    main()
