"""Explain Your Job to Grandma in One Line.

Cloud engineering translated into warehouse-and-soup terms
a grandmother can picture instantly.
"""

import os

line = (
    "Grandma, I'm a cloud engineer: I guard everyone's photos in a "
    "giant warehouse, so a laptop dropped in soup ruins nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
