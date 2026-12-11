# Revision notes — MST Blitz

This pass revisits the Kruskal solver built for the Minimum Spanning Tree
Blitz bounty and records what was checked before it moves to bundling.

## Solver design

The solver reads the whole input file as bytes and converts it to integers
in one pass, which keeps parsing cheap even at the largest sizes. Edges are
stored as (weight, u, v) triples and sorted by weight, the classic Kruskal
order. A disjoint-set union structure tracks components: path halving on
find and union by size keep the trees shallow, and the loop stops as soon
as n-1 edges have been accepted, so it never scans the tail of a large
sorted list once the tree is complete. All weights are exact Python
integers, so there is no rounding anywhere in the total. Degenerate inputs
are handled directly: a single vertex costs 0, and fewer than n-1 edges
means the graph cannot be connected, so the answer is -1.

## What was verified

- All 7 public examples reproduce byte-for-byte.
- 308 randomized cases, including disconnected and single-node graphs,
  match an independent heap-based Prim implementation exactly.
- Running the solver twice on the same input gives byte-identical output.
- At maximum input size the wall time is roughly 0.15-0.29 seconds with a
  warm cache, against a 1.05 second hidden limit; the practice test runs
  in about 0.14 seconds against a 1.5 second cap.

## Why the two-list union-find stayed

A single-array variant was tried in scratch and dropped: its path-halving
logic had a bug that hung a benchmark, so it was killed and never entered
the repository. The two-list form (parent array plus size array) is the
version that passed every check above, and there is no reason to trade a
verified structure for an unproven one at revision time.

## Remaining risk and next step

Docker is not available on this machine, so the local grading harness
could not be run; the checks above used a manual harness that replicates
the same /input and /output layout. The next step is for the coordinator
to bundle and submit this revision.
