#!/usr/bin/env python3
"""Write one short first-person line from a washing machine to /output/entry.txt.

The line is built from three parts so each voice beat is explicit:
  1. the spin boast,
  2. the sock defence,
  3. the lint-filter collection.
"""

MAX_CHARS = 280

SPIN_BOAST = "I spin at 1,400 RPM and still get blamed for one missing sock."
SOCK_DEFENCE = "I didn't lose it — it's in the lint filter with the others."
LINT_COLLECTION = "My collection grows."


def build_line() -> str:
    """Join the three parts into the single entry line."""
    parts = [SPIN_BOAST, SOCK_DEFENCE, LINT_COLLECTION]
    for part in parts:
        assert part.strip(), "every line part must be non-empty"
    line = " ".join(parts)
    assert "  " not in line, "joined line must not contain double spaces"
    return line


def validate(line: str) -> None:
    """Gate asserts: the entry must be a single non-blank line of 1-280 chars."""
    assert line.strip(), "entry line must not be blank"
    assert 1 <= len(line) <= MAX_CHARS, f"entry line must be 1-{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"


def main() -> None:
    line = build_line()
    validate(line)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
