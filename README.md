# The One-Sentence Dev Horror Story

[![make.fun · u-pad1221-the-one-sentence-dev-horror-story-767a61c9](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/putriwindiasty22/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/putriwindiasty22/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

One original horror story for developers, told in a single sentence: a Friday-evening deploy, a deleted backup, and a rollback script that was inside the backup. A tiny Python 3 program (standard library only) writes it to `/output/entry.txt`.

Referral code: `j9d1a2d9`

## The story

> On Friday at 6pm I deployed to production, then discovered the only backup was the one I had deleted that morning to make room for the deploy — and the rollback script was in it.

Three classic dev nightmares in one sentence — a Friday deploy, a database with no backup, and no way back — with the sting saved for the very last words.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The story is written to `out/entry.txt`.
