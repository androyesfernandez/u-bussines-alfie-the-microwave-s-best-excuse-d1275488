#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes the entry line to /output/entry.txt, exactly as-is:
no trailing newline, no extra output. The line is a single
sentence: the microwave mistook its own interior light for heat.
"""

import os

LINE = "My light's been on the whole time — I thought that was the heat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
