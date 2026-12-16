#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the single status line (<= 140 characters) to /output/entry.txt.
"""

LINE = (
    "3 A.M. status: production is down, we're awake and on it. "
    "The servers chose the worst possible hour to nap \u2014 "
    "we're waking them up now."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
