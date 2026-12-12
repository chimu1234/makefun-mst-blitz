"""Minimum Spanning Tree Blitz solver.

Reads the single graph file in /input (<id>.in) and writes the exact
minimum spanning tree weight, or -1 if disconnected, to /output/<id>.out.
Input: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2^62). Loops and parallel edges may occur.
"""

import os
from json import loads
from operator import itemgetter

# The kit fixes the input format exactly: plain decimal integers
# separated by one space, LF line endings, no sign or leading zeros.
# Turning the separators into commas therefore yields a JSON array of
# the same integers, and the C JSON scanner parses it about twice as
# fast as map(int, data.split()) at 100k edges. JSON integers are
# exact Python ints, so weights up to 2^62 - 1 lose nothing.
_SEPARATORS = bytes.maketrans(b" \n", b",,")


def solve(data):
    if data[-1:] == b"\n":
        data = data[:-1]
    nums = loads(b"[" + data.translate(_SEPARATORS) + b"]")
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    it = iter(nums)
    next(it)
    next(it)
    edges = list(zip(it, it, it))
    del nums, it, data
    edges.sort(key=itemgetter(2))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for u, v, w in edges:
        if u == v:
            continue
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                return total
    return total if taken == need else -1


def main():
    try:
        names = os.listdir("/input")
        in_dir, out_dir = "/input", "/output"
    except FileNotFoundError:
        names = os.listdir("input")
        in_dir, out_dir = "input", "output"
    name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
