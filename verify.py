#!/usr/bin/env python3
"""Independent verifier: the colouring in colouring.json is a 4-colouring
of K_15 with no monochromatic C_6.  Brute force over all 6-vertex subsets
and all distinct cycles on them.  Pure Python 3, no dependencies."""
import itertools
import json
import sys
from collections import Counter


def main(path="colouring.json"):
    data = json.load(open(path))
    n, k, m = data["n"], data["colours"], data["matrix"]
    assert len(m) == n and all(len(row) == n for row in m)
    for i in range(n):
        assert m[i][i] == -1
        for j in range(n):
            if i != j:
                assert 0 <= m[i][j] < k and m[i][j] == m[j][i]
    counts = Counter(m[i][j] for i in range(n) for j in range(i + 1, n))
    bad = 0
    total = 0
    for S in itertools.combinations(range(n), 6):
        for perm in itertools.permutations(S[1:]):
            cyc = (S[0],) + perm
            if cyc[1] > cyc[-1]:
                continue
            total += 1
            cs = [m[cyc[t]][cyc[(t + 1) % 6]] for t in range(6)]
            if len(set(cs)) == 1:
                bad += 1
    print(f"K_{n}, {k} colours, colour class sizes {dict(sorted(counts.items()))}")
    print(f"checked {total} distinct 6-cycles; monochromatic: {bad}")
    assert bad == 0
    print(f"Verified: no monochromatic C_6, so R_{k}(C_6) >= {n + 1}.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "colouring.json")
