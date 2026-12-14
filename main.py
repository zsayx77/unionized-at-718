"""Alarm-clock excuse entry: writes one funny line to /output/entry.txt."""

import os

LINE = (
    "I rang at 7:00, you snoozed at 7:09, threw me at the wall at 7:18 "
    "\u2014 congratulations, I've unionized and I'm taking the morning off."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
