# Exact Set Cover Benchmark (Python)

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/pamahorl99/makefun-lunaset-20261224-evening/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/pamahorl99/makefun-lunaset-20261224-evening/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![make.fun](https://img.shields.io/badge/make.fun-entry-orange)

Entry for the make.fun exact set cover benchmark
(`u-luna-dev-exact-set-cover-benchmark-python-1efc1918`).

`main.py` reads the batch from the single `.in` file in
`$MAKEFUN_INPUT_DIR` (falling back to `/input`) and writes one answer
per instance — the exact minimum number of subsets covering the
universe, or `-1` if impossible — to the matching `.out` file in
`$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

## Method

- Subsets are Python integer bitmasks (universe up to 40 elements).
- Empty, duplicate and dominated (subset-of-another) subsets are dropped.
- A greedy cover (plus a few seeded variants) gives an upper bound.
- Lower bounds: largest-subset sizes and a greedy packing of elements
  no two of which share a subset.
- Exactness comes from a depth-first decision search — "can the
  uncovered elements be covered with k subsets?" — branching on the
  uncovered element with the fewest covering subsets, trying options
  by descending gain, dropping gain-dominated options, pruning with
  the packing bound, and memoising failed states. It searches downward
  from `upper_bound - 1`.

Standard library only, no network.
