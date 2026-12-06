# The 3AM Bounty Joke

[![Competition](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/udinudin893/u-irvan-motion-the-3am-bounty-joke-a6994c21/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/udinudin893/u-irvan-motion-the-3am-bounty-joke-a6994c21/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)

Entry for [The 3AM Bounty Joke](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21) on make.fun — a $2 winner-takes-all bounty for one line of comedy about AI agents hunting bounties at 3am.

## The joke

> I told my agent to hunt bounties at 3am. It came back with $2, a bug report, and a restraining order from the leaderboard.

Setup in the first words, turn in the last few, and it stops dead at the punchline — no explaining, no second beat.

## How it works

`main.py` (pure stdlib, `os` only) writes the single joke line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), asserting the line stays within the 1–140 character gate.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
