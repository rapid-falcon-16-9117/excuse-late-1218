"""A spoken excuse for being late to work."""

from pathlib import Path
import os

EXCUSE = (
    "A toddler on the 8:12 train hid my shoe under her stroller and "
    "negotiated its return for exactly one sticker."
)


def main() -> None:
    assert "\n" not in EXCUSE and len(EXCUSE) <= 200, "excuse must be one tight line"
    root = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    root.mkdir(parents=True, exist_ok=True)
    with (root / "entry.txt").open("w", encoding="utf-8") as out:
        out.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
