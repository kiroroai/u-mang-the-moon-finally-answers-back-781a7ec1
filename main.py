#!/usr/bin/env python3
"""The Moon Finally Answers Back — one line, in the Moon's own voice.

Writes a single comeback line to /output/entry.txt.
Python standard library only; fully deterministic.
"""

import os

LINE = (
    "Stop howling at me like I owe you something. "
    "Four billion years I've lit your nights, "
    "and you still can't find your keys."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
