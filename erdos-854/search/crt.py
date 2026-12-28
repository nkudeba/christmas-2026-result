#!/usr/bin/env python3
"""Turns the residue classes printed by lsgap / lswarm into the witness x.

The search prints "p:c" for each odd prime p <= p_K: offset i in (0, G) is covered by p iff i == c (mod p). The witness is
the odd x with x == -c (mod p) for every such p, so x + i shares the prime p with p_K# exactly when i == c (mod p).
Usage:  ./lsgap 46 658 1500 102 | python crt.py 46 658      prints "46 658 x", the line format of witnesses_k46.txt.
"""
import sys

K, G = int(sys.argv[1]), int(sys.argv[2])
pairs = [tuple(map(int, t.split(":"))) for t in sys.stdin.read().split() if ":" in t]
x, M = 1, 2                                   # x odd
for p, c in pairs:
    t = (((-c) % p - x) * pow(M, -1, p)) % p
    x, M = x + M * t, M * p
print(K, G, x % M)
