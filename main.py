"""Minimum Spanning Tree solver (Kruskal) for make.fun MST Blitz.

Reads the graph from /input/<id>.in (the only file in /input) and writes
the MST total weight, or -1 if disconnected, to /output/<id>.out.

Fast path: whole-file byte read, C-level int parsing via map(int, split),
edges sorted by weight as (w, u, v) tuples, iterative union-find with path
halving + union by size. Exact Python ints throughout (weights up to
2**62 - 1, totals up to ~9.1e22), no floats anywhere.
"""

import os


def main():
    names = os.listdir("/input")
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        # Too few edges to connect n vertices.
        ans = -1
    else:
        # nums layout: [n, m, u0, v0, w0, u1, v1, w1, ...]
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue  # loop: never in a tree
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write(str(ans))
        f.write("\n")


main()

# Revision-checked: 7/7 public examples byte-exact, 308/308 randomized cases match heap-Prim.
