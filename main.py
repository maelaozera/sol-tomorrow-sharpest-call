#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (Dec 10, 2026) plus the single catalyst behind it.

Price context frozen at build time (Dec 9, 2026, ~23:15 CST, CoinGecko):
SOL $62.85, +6.5% over 24h, 24h range $58.68-$63.12. The program runs
in a sandbox with no network, so the call below is baked in, not fetched.

The sentence is assembled from its parts and validated before it is
written: the bounty scores one sentence of 1-160 characters, so a call
that drifts past the limit must fail loudly here instead of shipping
a truncated or over-long entry.
"""

import os

# The call, as structured parts: target, date, and the single catalyst.
TARGET = "$66.20"
DAY = "Dec 10"
CATALYST = (
    "spot ETF buyers absorb the $63 supply wall, forcing short perps "
    "to cover and chase the breakout higher"
)

MAX_LEN = 160


def build_call() -> str:
    sentence = f"SOL hits {TARGET} on {DAY} as {CATALYST}."
    if not 1 <= len(sentence) <= MAX_LEN:
        raise ValueError(
            f"call must be 1-{MAX_LEN} characters, got {len(sentence)}: {sentence!r}"
        )
    return sentence


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_call())


if __name__ == "__main__":
    main()
