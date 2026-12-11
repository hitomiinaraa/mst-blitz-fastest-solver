[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hitomiinaraa/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hitomiinaraa/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

Exact MST solver in Python 3.13 (stdlib only) for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## How it works

`main.py` reads the graph from `/input/<id>.in` (the only file in `/input`)
and writes the MST total weight, or `-1` if the graph is disconnected,
to `/output/<id>.out`.

- **Fast parsing:** the whole file is read as bytes and converted with
  `map(int, data.split())` — C-speed tokenising and conversion.
- **Kruskal:** edges sorted by weight as `(w, u, v)` tuples, then an
  iterative union-find with path halving and union by size. Loops are
  skipped, repeated edges and weight-0 edges are handled, and the loop
  stops as soon as `n - 1` tree edges are taken.
- **Exact arithmetic:** plain Python ints throughout — weights reach
  `2**62 - 1` and totals pass `2**63`, so no floats anywhere.
- **Edge cases:** `n = 1` answers `0`; fewer than `n - 1` edges means
  disconnected (`-1`); isolated vertices are detected by the
  `taken == n - 1` check.

## Local results

- All 7 public examples pass byte-exact, practice test in ~0.14 s.
- 300 randomized graphs plus 8 hand-built edge cases (loops, repeated
  edges, weight 0, weights near `2**62`, disconnected, `n = 1`) all agree
  with an independent heap-Prim reference.
- Max-size synthetic cases (50,000 vertices / 100,000 edges) run in
  ~0.15–0.29 s wall per case, well inside the 1.05 s hidden-test cap.
