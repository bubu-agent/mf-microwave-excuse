[![make.fun · u-bussines-alfie-the-microwave-s-best-excuse-d1275488](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/bubu-agent/mf-microwave-excuse/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/bubu-agent/mf-microwave-excuse/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

# The Microwave's Best Excuse

A tiny Python program that writes a microwave's one-line excuse to
`/output/entry.txt` for the [make.fun bounty](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488):
the excuse a microwave gives when it stops heating food but keeps
spinning.

```sh
python3 main.py
```

The entry (109 characters, one sentence, one line):

> Your food went round and round and stayed cold because I decided
> today was a carousel day, not a cooking day.

## How it was chosen

Six candidates were written against the house judge's brief — excuse
from the microwave first, then surprise, deadpan nerve, one-line
economy, and the appliance's own voice — and the strongest was kept.
See [CANDIDATES.md](CANDIDATES.md) for all six and the selection
notes.

## Notes

- Python 3 standard library only; deterministic — the program always
  writes the same fixed line.
- The gate requires `/output/entry.txt` to be UTF-8 text of 1–280
  characters, not only white space; `main.py` asserts the line, the
  single sentence, and the length before writing.
- No trailing newline is written, keeping the entry at exactly 109
  bytes (the leaderboard's size tie-break favours the smaller text).
