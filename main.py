#!/usr/bin/env python3
"""Indonesia in One Line.

Writes exactly one line to /output/entry.txt: a single vivid scene
promoting Indonesia to someone who has never been there.
No network, no deps, no shell: the line is hardcoded below.
"""

import os

LINE = (
    "At 4 a.m. on Mount Bromo the fog pulls back and a sea of clouds "
    "catches fire beneath your feet, the crater breathing sulfur into "
    "the cold \u2014 Indonesia doesn't ask you to visit, it dares you "
    "to stay home."
)


def main() -> None:
    # Gate: exactly one line, 1-280 chars, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
