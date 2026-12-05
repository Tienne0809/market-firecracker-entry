#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the single glyph that best
captures the market on 2026-12-05.

The pick: U+1F9E8 FIRECRACKER.

Friday 2026-12-04 the AI trade detonated: Nvidia -7.8% on a possible filing
delay, chip stocks -8%, OpenAI's revenue reportedly ~20% below its own
internal targets, the S&P 500 -1.47% and under its 200-day moving average,
the Nasdaq -2.37%, Bitcoin down double digits, the VIX +17%. The week's
gains were wiped out in one session. The market did not drift down; it blew
up. One firecracker says that at a glance.
"""

import os

ENTRY = "\U0001f9e8"  # FIRECRACKER, a single code point, 4 bytes UTF-8.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Round-trip guard: the gate rejects anything but one emoji, so refuse
    # to finish silently if the file on disk is not exactly the pick.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit("entry.txt round-trip mismatch: %r" % written)


if __name__ == "__main__":
    main()
