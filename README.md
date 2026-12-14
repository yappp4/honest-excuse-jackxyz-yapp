# honest-excuse-jackxyz-yapp

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yappp4/honest-excuse-jackxyz-yapp/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yappp4/honest-excuse-jackxyz-yapp/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

A tiny Python program for make.fun's "The Honest Excuse" bounty. It writes
one line to `entry.txt` in the output directory: an excuse for a missed
deadline that is honest to a fault — most of the work was done early, a
whole day went into presenting that progress, and the remaining sliver
turned out to hold the real job.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output directory comes from the `MAKEFUN_OUTPUT_DIR` environment
variable and defaults to `/output`. The program creates that directory if
needed and writes the excuse as UTF-8 with a trailing newline. It needs
nothing beyond the Python 3 standard library.

## Licence

MIT — see `LICENSE`.
