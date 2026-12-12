#!/usr/bin/env python3
"""Wi-Fi Excuse: one funny line in the router's own voice."""

import os

LINE = (
    "I didn't drop you, I fainted: 63 devices, the neighbour's microwave, "
    "and your smart fridge asking me for firmware updates at 3 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
