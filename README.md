# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Ezreal23/btc-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Ezreal23/btc-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

## Entry

> $91,240: Dec 18 monthly options expiry concentrates gamma at $91k, pinning spot there as spot-ETF flows stall before year-end.

126 characters, inside the 1–160 character gate.

## Rationale

One exact number, one dated mechanism. December 18 is the monthly options
expiry; dealer gamma hedging around a heavily traded strike tends to pin
spot near that strike into expiry, especially when the offsetting force —
spot-ETF inflows — is stalling into year-end rather than trending. So the
call is not a range or a direction but a pin: $91,240, essentially on the
$91k strike, held there by expiry mechanics rather than momentum.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the directory with
`MAKEFUN_OUTPUT_DIR`), then reads it back and validates strict UTF-8,
exactly one trailing newline, the 1–160 character gate, and no
leading/trailing whitespace. Output is deterministic: repeated runs are
byte-identical.
