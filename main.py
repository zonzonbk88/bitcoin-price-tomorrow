#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for the Binance BTC/USDT daily close at
00:00 UTC on 2026-12-07, plus one sentence of reasoning, to /output/entry.txt.

The call is grounded in the market as of the evening of 2026-12-05 (+07):
BTC ~$42,200 after a ~17% one-day crash, a Friday-evening flash crash below
$42,000 that triggered a ~$3.79B liquidation flush, and an intraday wick low
near $40,800. The close is called just above that wick: the flush wiped out
the leveraged longs, so sellers are exhausted.
"""

import os
import re

ENTRY = (
    "Bitcoin closes at $41,500. "
    "Friday's liquidation flush wiped out the leveraged longs, "
    "so with sellers exhausted the close settles just above today's wick low."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the gate before writing: 1-280 chars, exactly one price.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert len(re.findall(r"\$[\d,]+", ENTRY)) == 1, "entry must hold one price"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
