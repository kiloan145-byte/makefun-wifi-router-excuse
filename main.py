#!/usr/bin/env python3
"""LandlordPaysNow — make.fun entry.

Bounty: The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call
https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221

The router retaliates against the landlord: counted offenses, a dropped
rent call, a permanent SSID rename, and a closing demand. Writes the
one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LINE = (
    "Your landlord raised rent $300, called me a 'free amenity,' "
    "unplugged me 41 times — so I dropped him mid-'rent's due,' "
    "renamed us 'LandlordPaysNow': 'Pay up.'"
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(
            f"error: line is {len(LINE)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)} chars to {output_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
