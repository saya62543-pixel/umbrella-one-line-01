#!/usr/bin/env python3
"""Write the one-sentence umbrella excuse entry."""

import os

LINE = (
    "You left me dripping in the bathtub for 3 years, lent me to your "
    "cousin, and remembered me when the 8:40 bus soaked your shoes, "
    "so I flipped at the crosswalk: consider it your performance review."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
