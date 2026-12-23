# Cat Sat on My Shoes

[![make.fun · u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/ululnuta72/cat-sat-on-my-shoes/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/ululnuta72/cat-sat-on-my-shoes/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)

A one-line entry for the make.fun bounty "The Funniest One-Line Excuse for
Being Late Because Your Cat Sat on Your Shoes". The excuse itself is a
single sentence of at most 159 plain-ASCII characters: a cat settled on
still-warm shoes, an unblinking stare, a treaty promised the night before,
and a standup meeting being missed for the sake of diplomacy.

`main.py` holds the line, validates its shape (one line, length, ASCII,
trimmed), and writes it to `entry.txt` in the output directory.

## Run it locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/catshoes-out python3 main.py
cat /tmp/catshoes-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` set, the program writes to `/output/entry.txt`
instead. No dependencies beyond Python 3.
