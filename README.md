[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/trtglhdry-commits/shortest-path-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/trtglhdry-commits/shortest-path-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — Fastest Solver Wins

A Python 3.13 (stdlib only) exact single-source shortest path solver for
large sparse directed graphs with non-negative integer weights.

## How it works

- **One Dijkstra per distinct query source** (heapq), with queries grouped
  by source so repeated sources cost nothing extra.
- **Early stop**: the run for a source ends the moment every target of that
  source is settled — no wasted exploration.
- **CSR adjacency** built with counting sort: flat neighbour/weight arrays,
  cache-friendly scans, no per-edge objects.
- **Fast parsing**: the whole case is read as bytes and converted in one
  C-speed `map(int, data.split())` pass.
- **Exact integers throughout** — answers can reach ~10^16, so no floats
  anywhere.
- **Touched-node reset**: the distance array is reset only for nodes a run
  actually visited, keeping many-source cases cheap.

## Run

The harness places one case at `/input/<id>.in`; the solver writes
`/output/<id>.out`, one exact answer per query line (`-1` if unreachable).
