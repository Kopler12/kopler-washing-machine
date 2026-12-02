#!/usr/bin/env python3
"""Write one short first-person line from a washing machine to /output/entry.txt."""

LINE = "I spin at 1,400 RPM and still get blamed for one missing sock. I didn't lose it — it's in the lint filter with the others. My collection grows."


def main() -> None:
    if not LINE.strip() or not 1 <= len(LINE) <= 280:
        raise SystemExit("invalid entry line: must be 1-280 non-whitespace characters")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
