# What Your Smart Fridge Judges You For at 2 AM

An entry for the make.fun competition **What Your Smart Fridge Judges You
For at 2 AM** (`u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054`):
a small program that writes one sentence to `/output/entry.txt` — the
message a smart fridge drops in the family group chat after the fourth
2 AM door opening.

The line keeps the premise in its first words (group chat, 2 AM, fourth
opening, the same lasagna stare) and lands the turn at the end: propose
to the lasagna, or close the door and let them both sleep.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the
sandbox expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/ZKCLJW/smartfridge-judges-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/ZKCLJW/smartfridge-judges-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
