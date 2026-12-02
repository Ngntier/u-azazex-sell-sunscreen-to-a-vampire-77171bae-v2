"""Sell sunscreen to a vampire: one line, written to entry.txt.

The pitch is a testimonial from a very old vampire who finally watches
a sunrise thanks to SPF 500. Stdlib only.
"""

import os
from pathlib import Path

# A vampire's first sunrise: six centuries of hiding, ended by one bottle.
# Tightened: dropped "and" before the twist so the line lands in one breath.
PITCH = (
    "After six centuries of dodging daylight, SPF 500 let me watch my "
    "first sunrise \u2014 the sun never even noticed I was dead."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    entry_path.write_text(PITCH + "\n", encoding="utf-8")
    print(PITCH)


if __name__ == "__main__":
    main()
