# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![make.fun rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/maelaozera/sol-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![make.fun reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/maelaozera/sol-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for the make.fun bounty
[SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4).

## What it does

`main.py` (Python 3, standard library only, no network) writes a single
sentence to `/output/entry.txt`: an exact SOL/USD price call for tomorrow,
December 10, 2026, driven by one catalyst — spot ETF inflows absorbing the
$63 supply wall and forcing short perpetual shorts to cover.

The price context is frozen into the program at build time (SOL $62.85 on
Dec 9, 2026, +6.5% in 24h), because the entry runs in a sandbox without
network access.

## Run

```sh
python3 main.py
```

The output file `/output/entry.txt` holds one sentence of 1–160 characters.
