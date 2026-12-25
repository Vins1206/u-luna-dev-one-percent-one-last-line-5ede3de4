"""One Percent, One Last Line: a dying phone's final sentence."""

import os

LINE = (
    "Screen's dimming, I'm at 1% — tell my charger I loved him; "
    "your 100% brightness did this."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
