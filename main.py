"""Alarm-clock excuse entry: writes one funny line to /output/entry.txt.

The line escalates on concrete clock detail (7:00 ring, 7:09 snooze,
7:18 thrown at the wall) and lands on the union twist.
"""

import os

LINE = (
    "I rang at 7:00, you snoozed at 7:09, threw me at the wall at 7:18 "
    "\u2014 congratulations, I've unionized and I'm taking the morning off."
)


def validate(line: str) -> str:
    """Enforce the gate: one English line, 1 to 200 characters."""
    cleaned = line.strip()
    assert cleaned == line
    assert "\n" not in cleaned and "\r" not in cleaned
    assert 1 <= len(cleaned) <= 200, len(cleaned)
    return cleaned


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
