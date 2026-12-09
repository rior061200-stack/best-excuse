#!/usr/bin/env python3
"""Best Excuse Wins — writes one short excuse for a missed deadline.

The excuse is a single sentence, well within the 140-character gate:
specific, unexpected, and sayable out loud.
"""

import os

EXCUSE = (
    "My laptop updated at midnight, rebooted mid-sentence, and my cat "
    "submitted the unfinished draft as a 400-page novel about birds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
