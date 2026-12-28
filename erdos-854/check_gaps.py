#!/usr/bin/env python3
"""Checks that every even g from 2 to 660 is a gap between consecutive integers coprime to 199#.

199# is the product of the first 46 primes (found here by a sieve). witnesses_k46.txt has lines "46 g x". For each line
this script checks, with Python's exact integers:
  1 <= x and x + g <= 199# - 1          (one period),
  gcd(x, 199#) = gcd(x + g, 199#) = 1  (both ends coprime to 199#),
  gcd(x + i, 199#) > 1 for 0 < i < g   (nothing in between is coprime),
so x and x + g are consecutive integers coprime to 199#. It then checks that every even g in [2, 660] has a line.
Self-test: a copy with the x of g = 660 moved by 2, and a copy without the line for g = 330, must both be refused.

Pure Python 3, no packages. Usage (from this folder):  python check_gaps.py     Exit code 0 only if every check passes.
"""
import os
import sys
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
K, GMAX = 46, 660


def first_primes(k):
    s = bytearray([1]) * 2000
    s[0:2] = b"\0\0"
    for i in range(2, 45):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(2000) if s[i]][:k]


PS = first_primes(K)
P = 1
for p in PS:
    P *= p


def problems(rows):
    seen = set()
    for kk, g, x in rows:
        if kk != K:
            return "g=%d: wrong level %d" % (g, kk)
        if not (1 <= x and x + g <= P - 1):
            return "g=%d: outside one period" % g
        if gcd(x, P) != 1 or gcd(x + g, P) != 1:
            return "g=%d: an end shares a prime with 199#" % g
        if any(gcd(x + i, P) == 1 for i in range(1, g)):
            return "g=%d: a point in between is coprime to 199#" % g
        seen.add(g)
    missing = [g for g in range(2, GMAX + 1, 2) if g not in seen]
    return "no witness for g = %s" % missing[:5] if missing else None


rows = [tuple(int(t) for t in ln.split()) for ln in open(os.path.join(HERE, "witnesses_k46.txt"), encoding="utf-8")
        if ln.strip() and not ln.startswith("#")]
bad = problems(rows)
if bad:
    print("FAILED:", bad)
    sys.exit(1)
print("PASS p_46 = %d: %d witnesses; every even g in [2,%d] is a gap between consecutive integers coprime to %d#"
      % (PS[-1], len(rows), GMAX, PS[-1]))
moved = [(k, g, x + 2) if g == 660 else (k, g, x) for k, g, x in rows]
dropped = [r for r in rows if r[1] != 330]
if not (problems(moved) and problems(dropped)):
    print("FAILED: the self-test accepted a damaged copy")
    sys.exit(1)
print("PASS self-test: refused a copy with x of g=660 moved by 2 (%s) and one without g=330 (%s)"
      % (problems(moved), problems(dropped)))
print("ALL CHECKS PASSED")
