"""The Cat's One-Line Resignation Letter.

Writes one line (at most 25 words) to /output/entry.txt: a house cat
formally resigning its job of living with its human.
"""

import os

LINE = (
    "Management, I hereby resign for the position next door: dinner at "
    "five, nobody calls it 'din-din,' and no 'little trip' ends with a "
    "thermometer."
)


def main() -> None:
    # Gate self-check: one line, at most 25 words, 1-200 characters.
    assert "\n" not in LINE
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) + 1 <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
