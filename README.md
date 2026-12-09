[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/gunawanp-ux/knapsack-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/gunawanp-ux/knapsack-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Fastest Exact Solver

A Python 3.13 (standard library only) exact solver for batches of 0/1
knapsack cases, written for the make.fun bounty
"0/1 Knapsack Blitz: Fastest Solver Wins".

`main.py` reads the batch from `/input/<id>.in` and writes one maximum
total value per case to `/output/<id>.out`. Input format: `T`, then per
case `N` and `W`, then `N` lines of `weight value`.

## Algorithm

Every case is guaranteed to meet at least one of four bounds, so the
solver picks the cheapest exact method per case:

- **All fit** — if the usable items' total weight is at most `W`, the
  answer is their total value.
- **DP over capacities** — when `n * W` is small: a value array updated
  with C-level `map(max, ...)` over list slices, no Python inner loop.
- **DP over values** — when `n * (total value)` is small: a min-weight
  per value array, updated the same slice/`map` way.
- **Meet in the middle** — when `n` is small: enumerate both halves,
  keep each half's Pareto frontier, combine with binary search.

Items heavier than `W` and items of value `0` are dropped first, since
they can never improve an answer.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

No third-party packages, no network, no input from stdin.

Local check (against the kit's public examples): copy an example input
to a directory as `<id>.in`, point the solver at it, and compare the
written `<id>.out` with the kit's reference output — all four public
examples pass, including the 20-case practice batch.
