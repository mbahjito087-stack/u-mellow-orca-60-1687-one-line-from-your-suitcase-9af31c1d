#!/usr/bin/env python3
"""One line from a suitcase that has been home for a while now."""

from pathlib import Path

LINE = (
    "Six days by the door on one good wheel, still zipped, your damp "
    "swimsuit fermenting in here against a snow globe you never wanted."
)


def destination() -> Path:
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    destination().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
