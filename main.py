"""The cat resigns, formally, in one line for /output/entry.txt.

HR has been notified. HR is also asleep.
The resignation is effective after breakfast.
"""

from pathlib import Path

LETTER = (
    "Dear Dave, after 6 years I resign: the 5 a.m. breakfast shift "
    "was never in my contract, and the box situation is unacceptable."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
