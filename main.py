#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single deterministic BTC/USD forecast (1-280 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network access,
no reads outside this repository.

Forecast target: 21:00 WIB (14:00 UTC) on 5 December 2026.
Research snapshot (4 Dec 2026, ~05:28 UTC): BTC ~$52,000 after the
3 Dec quantum-scare flush to $50,855 (-10.6% in 24h, $1.9B of longs
liquidated); basing near $52,000 with the $53,500 level as the nearest
resistance above and $50,800 as the invalidation level below.
"""

import os

ENTRY = (
    "BTC/USD $53,800 at 21:00 WIB 5 Dec 2026. "
    "After the 3 Dec quantum-scare flush to $50,855 "
    "(-10.6% in 24h, $1.9B longs liquidated), "
    "BTC is basing near $52,000; "
    "a relief bounce through $53,500 resistance is the base case. "
    "Losing $50,800 or fresh quantum news changes the call."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    text.encode("utf-8")  # validate UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
