# Minimum Spanning Tree Blitz — fastest solver

![bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chimu1234/makefun-mst-blitz/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chimu1234/makefun-mst-blitz/reward.svg)

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Task

`main.py` (Python 3.13, standard library only) reads the single graph
file in `/input` (`<id>.in`) and writes the answer to `/output/<id>.out`.
The first line is `n m`; the next `m` lines are undirected edges
`u v w` with 0-based vertices and `0 <= w < 2^62`
(`1 <= n <= 50,000`, `0 <= m <= 100,000`). It writes the exact total
weight of a minimum spanning tree, or `-1` when the graph is not
connected. A single vertex answers `0`. Loops and parallel edges may
occur; the answer can exceed 2^63 and is written in full.

## Algorithm

Kruskal's algorithm, tuned for where the time actually goes at
100k edges — parsing and sorting, not union-find:

- **Parsing.** The kit fixes the input format exactly (plain decimal
  integers, one space between them, LF line endings), so replacing the
  separators with commas yields a JSON array of the same integers.
  The C JSON scanner parses it about twice as fast as
  `map(int, data.split())`, and JSON integers are exact Python ints,
  so 62-bit weights lose nothing.
- **Sorting.** Edges are `(u, v, w)` triples built by one `zip` over
  the parsed integers, sorted with `key=itemgetter(2)` so comparisons
  are plain integer compares extracted in C.
- **Union-find.** Path halving plus union by size (no recursion, so a
  49,800-vertex chain cannot blow the stack), loops skipped before any
  find, and an early exit as soon as `n - 1` edges are taken.
  `n == 1` and `m < n - 1` answer immediately.

Variants benchmarked and rejected: tuple edges `(w, u, v)`, packed-int
edges, Prim with a heap, Borůvka, partial selection of the smallest
edges (the dense test's heaviest-1% vertex defeats it), small-weight
bucketing, and an isolated-vertex pre-check. On the build machine the
chosen design ran the kit practice test (17,600 vertices, 50,600
edges) end to end in about 0.13 s including interpreter start, and a
synthetic `n = 50,000, m = 100,000` random graph in about 0.19 s
in-process — well inside the 1.05–1.28 s per-test caps.

## Correctness

- All 7 kit examples (including the practice test) reproduce the
  reference outputs exactly.
- 3,000 random small graphs (loops, parallel edges, equal weights,
  weights up to 2^62 − 1, disconnected cases) match an independent
  Prim reference.
- Targeted cases: `n = 2`, no edges, loop-only, parallel equal edges,
  and a tree weight of `3 * (2^62 - 1) > 2^63`.
- Two consecutive runs write byte-identical output; the program
  writes only to `/output` and runs fine from a read-only directory.

## License

MIT — see `LICENSE`.
