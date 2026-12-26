"""Funniest one-line world prediction for 2030.

Everything automated gets eerily competent — fridge, car, traffic —
so the luxury of 2030 is a human who still gets your name wrong.
The line is 148 characters, inside the 180-character limit.
"""

import os
from pathlib import Path

LINE = (
    "In 2030 your fridge will order groceries, your car will gossip "
    "with traffic, and you'll pay a premium for a café where a human "
    "gets your name wrong."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
