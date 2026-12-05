#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single line, in the rice cooker's own voice, to /output/entry.txt.
No network, no extra files, no dependencies.
"""

import os

LINE = (
    "Every night you lift my lid and sigh at the burnt crust \u2014 "
    "after twelve years, I'll confess: the crust is the only thing "
    "I meant to cook."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
