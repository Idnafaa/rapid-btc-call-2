#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one committed line calling Bitcoin's next move to /output/entry.txt.

The call, made 2026-12-05 with BTC at $44,516 (CoinGecko, 24h range
$42,615-$53,521, -15.7% on the day): the $42.6k low was a capitulation
wick, so the near-term path is a short-covering relief bounce toward
$48k inside 24 hours -- but the broader trend is still down, so the
bounce is a relief rally, not a bottom.
"""

import os

CALL = (
    "BTC bounces off the $42.6k capitulation wick toward $48k within "
    "24 hours as trapped shorts cover, but it is a relief rally inside "
    "a downtrend, not a bottom."
)


def main() -> None:
    # The gate: entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, outside the gate"
    assert CALL.strip(), "call must not be blank"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL)
    print(f"wrote {len(CALL)} chars to {path}")


if __name__ == "__main__":
    main()
