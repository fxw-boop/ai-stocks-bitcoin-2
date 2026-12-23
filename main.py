"""AI Stocks or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt.
Gate: UTF-8 text of 1 to 180 characters, not only whitespace.
"""

import os

LINE = (
    "AI stocks win the next 12 months: earnings can compound every "
    "quarter, while Bitcoin still needs a new buyer to believe "
    "harder than the last one."
)


def main() -> None:
    assert LINE == LINE.strip() and "\n" not in LINE, "entry must be one clean line"
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
