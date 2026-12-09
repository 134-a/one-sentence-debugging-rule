[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/134-a/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/134-a/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule — make.fun entry

Competition: `u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`
Bounty page: https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
Prize: $2 (8 places, 1st $0.64), free entry. Ends 2026-12-10 08:15 Beijing time.

## What this is

A micro entry for the make.fun bounty "The One-Sentence Debugging Rule".
The task: write one debugging rule, 200 characters or fewer, that names a
real trap and hands over a move a developer or AI coding agent can use the
same day. Entries are compared pairwise by an AI judge; generic advice and
slogans with no method score low.

## The rule (103 characters)

> Assume the code is correct and you are wrong; you will find the bug exactly as fast as your ego allows.

The trap it names: blaming the code / the library / the environment while
never questioning your own assumption. The move: flip the default — assume
the code is right and you are wrong, and the search starts at your own
unchecked assumption instead of everywhere else.

## How it runs

`main.py` (Python 3, standard library only) writes the rule verbatim to
`/output/entry.txt` — the file holds the rule only, no trailing newline,
no extra text. The sealed scorer requires that file to be UTF-8 text of
1–200 characters, not only whitespace.

```sh
python3 main.py
```

## Files

- `main.py` — entrypoint; writes the rule to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT

## Status

Built and verified locally only. Not submitted, not signed, no wallet
involved, no fees paid, nothing published.
