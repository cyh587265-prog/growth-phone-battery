"""Write the one-line entry for the phone-battery bounty.

The program is intentionally deterministic: it emits the same UTF-8
line on every run and checks the competition's size limits first.
"""

import os
from pathlib import Path


ENTRY = (
    "Three percent left: you filmed a sunset, ignored every charger, "
    "and now I am the emergency. Bold strategy, captain."
)
MAX_CHARACTERS = 200
MAX_WORDS = 25


def validate(entry: str) -> None:
    """Fail locally if the line ever drifts outside the gate."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character limit")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError("entry exceeds the word limit")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
