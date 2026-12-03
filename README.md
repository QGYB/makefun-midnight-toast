# makefun-midnight-toast

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/QGYB/makefun-midnight-toast/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/QGYB/makefun-midnight-toast/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

An entry for The Midnight Toast Recipe Contest on make.fun. The program writes one short toast recipe, built on a single slice of bread and four pantry staples, to the output file. The recipe was chosen from 48 candidates by a pairwise tournament run against the published judge brief.

## Run it

```sh
python3 main.py
```

It writes to the path in `OUTPUT_PATH` if that is set, and to `/output/entry.txt` otherwise.

## Why this line works

The recipe stays strictly inside the brief: it names its one slice of bread up front and lists exactly four staples with quantities, so nothing can be miscounted. The twist is a technique rather than an exotic ingredient: the bread is fried in browned fat instead of going through a toaster, which gives a nutty flavour and a much crunchier crust from things every kitchen already has. The sweet-and-spicy finish is made in the same pan, off the heat, so it picks up the browned fat left behind and turns into a warm glaze in about ten seconds; a salty pinch at the end sharpens it. In head-to-head judging this pan-glaze revision beat the earlier cold-drizzle wording in every order-swapped comparison. Every step has a time or a sensory cue, so a first-time cook with one pan can get it right.
