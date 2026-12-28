#!/usr/bin/env python3
"""Checks every (n,r)-arc in data/ from scratch.

An (n,r)-arc in PG(2,q) is a set of n points with at most r of them on any line.  For each file
data/pg2_<q>_r<r>_n<n>*.txt this script
  1. builds PG(2,q) over the prime field GF(q) (integers mod q, inverses found by brute force),
  2. reads the points, checks the coordinates, that no point is the zero vector and that the n points are distinct,
  3. counts the points of the set on every one of the q^2+q+1 lines,
  4. checks the size is n and no line has more than r points, plus the two double-counting identities
     sum_k k*t_k = n(q+1) and sum_k k(k-1)*t_k = n(n-1), where t_k is the number of lines with k points.
It then
  5. computes two projective invariants (the secant distribution and the multiset of point types, i.e. for each
     point the sorted sizes of the q+1 lines through it) for the (205,12)-arcs: different invariants prove the
     arcs are pairwise inequivalent under PGammaL(3,q) (equal invariants would prove nothing);
  6. runs a self-test: every arc with one extra point added on a full line must be refused.

Pure Python 3, no packages, relative paths only.  Usage (from this folder):  python check_arcs.py
Exit code 0 only if every check passes.
"""
import collections
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def need(ok, what):
    if not ok:
        print("FAILED:", what)
        sys.exit(1)


def plane(q):
    need(q > 1 and all(q % d for d in range(2, q)), "q must be prime")
    inv = {a: b for a in range(1, q) for b in range(1, q) if a * b % q == 1}
    need(len(inv) == q - 1, "GF(q) inverses")

    def norm(v):
        for c in v:
            if c % q:
                i = inv[c % q]
                return tuple(x * i % q for x in v)
        return None

    pts = sorted({norm((a, b, c)) for a in range(q) for b in range(q) for c in range(q) if (a, b, c) != (0, 0, 0)})
    need(len(pts) == q * q + q + 1, "number of points of PG(2,q)")
    return norm, pts                                    # lines are the same triples (duality), point p on line L iff L.p = 0


def read_points(path, q, norm):
    out = []
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            ln = ln.split("#")[0].strip()
            if not ln:
                continue
            xyz = [int(t) for t in ln.split()]
            need(len(xyz) == 3 and all(0 <= t < q for t in xyz), "%s: coordinates in range" % path)
            v = norm(tuple(xyz))
            need(v is not None, "%s: zero vector" % path)
            out.append(v)
    return out


def secants(P, q, lines):
    S = set(P)
    return {L: sum(1 for p in S if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0) for L in lines}


def invariant(P, q, cnt):
    dist = tuple(sorted(collections.Counter(cnt.values()).items()))
    types = collections.Counter()
    for p in P:
        types[tuple(sorted(k for L, k in cnt.items() if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0))] += 1
    return dist, tuple(sorted(types.items()))


def main():
    files = sorted(glob.glob(os.path.join(HERE, "data", "pg2_*_r*_n*.txt")))
    need(files, "no arc files found in data/")
    planes, invs, arcs = {}, {}, []
    for path in files:
        name = os.path.basename(path)
        m = re.match(r"pg2_(\d+)_r(\d+)_n(\d+)", name)
        q, r, n = (int(t) for t in m.groups())
        if q not in planes:
            planes[q] = plane(q)
        norm, lines = planes[q]
        P = read_points(path, q, norm)
        need(len(set(P)) == len(P), name + ": points distinct")
        need(len(P) == n, name + ": size is n")
        cnt = secants(P, q, lines)
        t = collections.Counter(cnt.values())
        mx = max(cnt.values())
        need(sum(k * v for k, v in t.items()) == n * (q + 1), name + ": incidence count")
        need(sum(k * (k - 1) * v for k, v in t.items()) == n * (n - 1), name + ": pair count")
        need(mx <= r, name + ": a line has %d > %d points" % (mx, r))
        print("PASS q=%d r=%d n=%d max line=%d lines=%d secant distribution %s  (%s)"
              % (q, r, n, mx, len(lines), dict(sorted(t.items())), name))
        arcs.append((name, q, r, P, cnt))
        if (q, r, n) == (19, 12, 205):
            invs[name] = invariant(P, q, cnt)

    if invs:
        distinct = len(set(invs.values()))
        need(distinct == len(invs), "the (205,12)-arcs do not all have different invariants")
        print("PASS %d (205,12)-arcs in PG(2,19) have %d different invariants: pairwise inequivalent" % (len(invs), distinct))

    # self-test: add one point on a full line; the checker logic must refuse it
    refused = 0
    for name, q, r, P, cnt in arcs:
        norm, lines = planes[q]
        S = set(P)
        L = next(L for L, k in cnt.items() if k == r)
        extra = next(p for p in lines if p not in S and (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0)
        bad = secants(P + [extra], q, lines)
        if max(bad.values()) > r:
            refused += 1
    need(refused == len(arcs), "self-test: a corrupted arc was accepted")
    print("PASS self-test: %d of %d corrupted arcs (one point added on a full line) refused" % (refused, len(arcs)))
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
