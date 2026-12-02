#!/usr/bin/env python3
"""Entry for The Dinner Table Argument Line on make.fun.

Writes one plain-text sentence (at most 180 characters) stating an
unpopular food opinion to /output/entry.txt, where the sealed gate
scorer reads it.
"""

from pathlib import Path

LINE = "Ketchup belongs on pasta, and the only reason Italians are furious is they never thought of charging $24 for it first."

MAX_CHARS = 180


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= MAX_CHARS
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
