#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single one-line tiny story to /output/entry.txt.
The line: a woman waters for forty years the lemon tree her husband
planted the day he left; it finally bears fruit the morning his
obituary arrives. Character, turn, ending that lands — in one line.
"""

import os

LINE = (
    "For forty years she watered the lemon tree her husband planted "
    "the day he left, and it finally bore fruit the morning his "
    "obituary arrived."
)


def main() -> None:
    text = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
    # not only white space, and a single line — one whole story.
    assert 1 <= len(text) <= 240, f"line must be 1-240 chars, got {len(text)}"
    assert "\n" not in text and text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
