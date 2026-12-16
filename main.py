#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the single status line to /output/entry.txt. The line is checked
against the same gate the scorer applies before it is written: UTF-8 text
of 1 to 140 characters, not only white space, with no trailing newline so
the character count is exactly what the judge sees.
"""

MAX_CHARS = 140

LINE = (
    "3 A.M. status: production is down, we're awake and on it. "
    "The servers chose the worst possible hour to nap \u2014 "
    "we're waking them up now."
)


def validate(line: str) -> str:
    """Enforce the entry gate; refuse to write an invalid line."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # must be encodable as UTF-8
    return line


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
