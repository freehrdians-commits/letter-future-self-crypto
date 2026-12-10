"""Letter to Your Future Self: One Crypto Lesson.

Writes a single-line letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only.
"""

import os

LETTER = (
    "Dear future me, remember the night you kept refreshing the chart while "
    "Mum waited for you to blow out her birthday candles, and the coin fell "
    "anyway. The lesson was never the price — it was trading an evening "
    "I can never buy back for a number that had forgotten me by morning. "
    "Next time the screen glows at dinner, put the phone face down. "
    "Love, me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = LETTER.strip()
    assert 1 <= len(text) <= 500, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
