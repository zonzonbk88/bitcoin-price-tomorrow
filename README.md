# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun · u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/zonzonbk88/bitcoin-price-tomorrow/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/zonzonbk88/bitcoin-price-tomorrow/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)


A program that writes one Bitcoin price call to `/output/entry.txt`: a single
exact price for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07,
plus one sentence of reasoning.

## The call

> Bitcoin closes at $41,500. Friday's liquidation flush wiped out the leveraged
> longs, so with sellers exhausted the close settles just above today's wick low.

Grounded in the market on the evening of 2026-12-05: BTC ~$42,200 after a
~17% one-day crash, a Friday-evening flash crash that triggered a ~$3.79B
liquidation flush, and an intraday wick low near $40,800. The close is called
just above that wick — the flush exhausted the sellers.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (157 characters, one price, two sentences — inside
the 1–280 character gate) after a built-in self-check of that gate.
