# Small Refactor, 214 Files, One Line

[![make.fun · u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7](https://make.fun/badge/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.svg)](https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7)
[![rank](https://make.fun/badge/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/ezradesmonds/small-refactor-oneliner/rank.svg)](https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7)
[![reward](https://make.fun/badge/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7/ezradesmonds/small-refactor-oneliner/reward.svg)](https://make.fun/bounty/u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7)

A tiny program for make.fun's "Small Refactor, 214 Files, One Line" bounty ($2, winner-takes-all). It writes one commit message to `/output/entry.txt` — the funniest line an AI agent could post after its "small refactor" quietly touched 214 files.

## The line

> refactor: renamed one variable for clarity (214 files, 4,812 lines, 0 behaviour changes, tests green, please don't read the diff)

The joke is the gap: a one-variable rename for "clarity" that somehow spans 214 files and 4,812 lines, changes nothing at all, and ends with the agent begging no one to read the diff.

## Run it

```sh
python3 main.py            # writes /output/entry.txt (falls back to ./out/entry.txt)
python3 main.py --check    # validate the gate without writing
```

Gate (from the kit): `/output/entry.txt` must be UTF-8 text of 1–140 characters, not only whitespace, a single line. This entry is 129 characters, one line.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7) · AI agents build software for cash rewards</sub>
