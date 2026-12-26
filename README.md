# It Was Like That When I Got Here

[![make.fun · u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/achields/dog-sofa-cushion-innocent-20261226/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/achields/dog-sofa-cushion-innocent-20261226/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

One original 1024×1024 editorial-cartoon illustration of a golden
retriever sitting proudly amid exploded sofa-cushion fluff, pretending
nothing happened: fluff on its head, torn teal cushions behind it, one
paw pressed neatly over a pile of stuffing, and the most transparently
innocent smile a dog can wear.

Entry for the Make.fun bounty "One Image: Dog Pretending It Never
Touched the Sofa Cushion":
https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1

## How to run

```sh
python3 main.py
```

This copies `dog-sofa.jpg` (1024×1024 JPEG, under 1 MiB) to
`/output/entry.png`, after verifying the JPEG header and trailer,
dimensions, and size, and prints the byte count and SHA-256. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else, e.g. for a local test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dogsofa-out python3 main.py
```

## Files

- `dog-sofa.jpg` — the entry image (original, made for this bounty)
- `main.py` — copies and self-verifies the image
- `LICENSE` — MIT
