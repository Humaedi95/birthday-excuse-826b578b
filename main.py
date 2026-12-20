#!/usr/bin/env python3
"""Write one funny excuse for forgetting a birthday to /output/entry.txt."""

import os

EXCUSE = (
    "I didn't forget: at 2 a.m. I typed 'HAPPY BIRTHDAY!!' into my notes app, "
    "admired it for a full minute, and went back to sleep convinced you'd received it."
)


def main() -> None:
    assert "\n" not in EXCUSE and len(EXCUSE) <= 200, "entry must be one line, max 200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
