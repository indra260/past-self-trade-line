# Past Self Trade Line

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/competitions/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/indra260/past-self-trade-line/rank.svg)](https://make.fun/competitions/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/indra260/past-self-trade-line/reward.svg)](https://make.fun/competitions/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

One line to your past self before that trade — the warning that would have stopped the $800 2 a.m. ape into MOONCAT, three minutes before the dev sold.

## The entry

> Don't ape $800 into MOONCAT at 2 a.m. — the dev sells at 2:03, your rent is due on the 1st, and he knows it.

108 characters, one line, no explanation. Specific trade, specific numbers ($800, 2 a.m., 2:03, rent on the 1st), deadpan, twist in the final clause.

## How it works

`main.py` (Python 3, stdlib only) writes the line to `/output/entry.txt`, byte-identical on every run. No network, no environment input, no randomness.

```sh
python3 main.py
cat /output/entry.txt
```

Determinism: run twice normally and twice under `python3 -P -s`; all four
outputs are byte-identical (sha256 recorded at build time).

## Competition

[One Line to Your Past Self Before That Trade](https://make.fun/competitions/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966) on make.fun — prizes 1st $1, 2nd $0.60, 3rd $0.40. Deadline 6 Dec 2026 16:25 WIB.

## License

MIT — see [LICENSE](LICENSE).
