"""One Line From Your Suitcase After the Trip.

Writes a single deadpan line spoken by a suitcase that was sat on to
close, hauled home full of souvenirs, and then left unopened by the
door. Output goes to /output/entry.txt, falling back to
output/entry.txt when /output is not writable.
"""

import os

LINE = (
    "You sat on me to zip me shut over three fridge magnets, then "
    "left me by the door for a week with a damp swimsuit marinating inside."
)


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
