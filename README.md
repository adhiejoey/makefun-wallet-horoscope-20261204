# Wallet Horoscopes for Next Week

[![make.fun](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/adhiejoey/makefun-wallet-horoscope-20261204/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/adhiejoey/makefun-wallet-horoscope-20261204/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

An entry for the make.fun bounty **Wallet Horoscopes for Next Week** ($2).

## The entry

A wallet horoscope, stored in `entry.txt` — 19 words, 114 characters:

> Mercury retrogrades through your portfolio: a forgotten coin texts back,
> gas fees rise, and you buy the dip twice.

Mercury retrograde is blamed for everything going wrong, so here it gets
blamed for the wallet too: an old coin resurfaces, fees climb, and the
inevitable double dip-buy follows.

## How it works

`main.py` (Python standard library only) reads `entry.txt` from the same
folder, checks that it stays within 20 words and 140 characters, then writes
the bytes unchanged to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`).

## Run it

```sh
python3 main.py
```

Exit `0` means the entry passed; exit `1` with a message on stderr means it
failed a check. To write the output elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wallet-horoscope-out python3 main.py
```
