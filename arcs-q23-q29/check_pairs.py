#!/usr/bin/env python3
"""Second checker for the arcs in data/, by a different method from check_arcs.py and sharing no code with it.

It never lists the lines of the plane.  For every pair of points of the set it computes the line through them as the
cross product, normalised with Python's pow(c, -1, q).  A line with k >= 2 points of the set is met by exactly
k(k-1)/2 pairs, so the largest number of collinear points is read off from the pair counts.

Usage (from this folder):  python check_pairs.py      Exit code 0 only if every arc passes.
"""
import collections
import glob
import itertools
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def norm(v, q):
    v = [x % q for x in v]
    k = next((x for x in v if x), 0)
    if not k:
        return None
    i = pow(k, -1, q)
    return tuple(x * i % q for x in v)


ok_all = True
for path in sorted(glob.glob(os.path.join(HERE, "data", "pg2_*_r*_n*.txt"))):
    name = os.path.basename(path)
    q, r, n = (int(t) for t in re.match(r"pg2_(\d+)_r(\d+)_n(\d+)", name).groups())
    rows = [tuple(int(t) for t in ln.split()) for ln in open(path, encoding="utf-8")
            if ln.strip() and not ln.lstrip().startswith("#")]
    P = {norm(p, q) for p in rows}
    good = (None not in P and len(P) == len(rows) == n and all(len(p) == 3 and all(0 <= x < q for x in p) for p in rows))
    pairs = collections.Counter()
    for (a, b, c), (d, e, f) in itertools.combinations(sorted(P - {None}), 2):
        pairs[norm((b * f - c * e, c * d - a * f, a * e - b * d), q)] += 1
    big = 0
    for m in pairs.values():
        k = int(round((1 + (1 + 8 * m) ** 0.5) / 2))
        good &= k * (k - 1) // 2 == m              # every pair count must be a triangular number
        big = max(big, k)
    good &= sum(pairs.values()) == n * (n - 1) // 2 and big <= r
    ok_all &= good
    print("%s q=%d r=%d n=%d largest collinear set %d, lines with >= 2 points %d -> %s"
          % ("PASS" if good else "FAIL", q, r, n, big, len(pairs), name))
sys.exit(0 if ok_all else 1)
