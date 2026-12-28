# Checks: arcs in PG(2,23) and PG(2,29)

## What is claimed

Each file in `data/` is a set of n distinct points of PG(2,q) with at most r points on every line, for
(q,r,n) = (23,14,293), (23,17,362), (23,18,388) and (29,17,454).

## Checkers in this folder (pure Python 3, no packages, run from this folder)

They are the two checkers of `../arcs/`, copied unchanged; both read every file `data/pg2_<q>_r<r>_n<n>*.txt`.

1. **`check_arcs.py`** builds PG(2,q) over the prime field, checks coordinates, non-zero vectors and distinctness, counts the
   arc points on all q²+q+1 lines, checks size and maximum and the identities Σ k·t_k = n(q+1) and Σ k(k−1)·t_k = n(n−1), and
   runs a self-test: each arc with one point added on a full line must be refused.
2. **`check_pairs.py`**, sharing no code with the first, never lists the lines: it computes the line through every pair of
   arc points, requires every pair count to be a triangular number k(k−1)/2 and reads off the largest collinear set.

Output of `python check_arcs.py` (Python 3.11.6, Windows; about 1 s):

```
PASS q=23 r=14 n=293 max line=14 lines=553 secant distribution {0: 5, 2: 12, 3: 4, 10: 4, 11: 32, 12: 98, 13: 144, 14: 254}  (pg2_23_r14_n293.txt)
PASS q=23 r=17 n=362 max line=17 lines=553 secant distribution {0: 8, 10: 4, 12: 4, 13: 18, 14: 43, 15: 92, 16: 144, 17: 240}  (pg2_23_r17_n362.txt)
PASS q=23 r=18 n=388 max line=18 lines=553 secant distribution {0: 7, 13: 3, 14: 15, 15: 37, 16: 81, 17: 168, 18: 242}  (pg2_23_r18_n388.txt)
PASS q=29 r=17 n=454 max line=17 lines=871 secant distribution {0: 4, 1: 4, 2: 16, 3: 4, 13: 10, 14: 31, 15: 146, 16: 334, 17: 322}  (pg2_29_r17_n454.txt)
PASS self-test: 4 of 4 corrupted arcs (one point added on a full line) refused
ALL CHECKS PASSED
```

Output of `python check_pairs.py`:

```
PASS q=23 r=14 n=293 largest collinear set 14, lines with >= 2 points 548 -> pg2_23_r14_n293.txt
PASS q=23 r=17 n=362 largest collinear set 17, lines with >= 2 points 545 -> pg2_23_r17_n362.txt
PASS q=23 r=18 n=388 largest collinear set 18, lines with >= 2 points 546 -> pg2_23_r18_n388.txt
PASS q=29 r=17 n=454 largest collinear set 17, lines with >= 2 points 863 -> pg2_29_r17_n454.txt
```

Both exit with code 0.

## Earlier checks (programs not included)

- A third checker of our own, written from the definition (every one of the q²+q+1 lines counted), accepted all four. It
  refused a copy with one extra point (15 points on a line for the (293,14)-arc), a point repeated as a scalar multiple, and
  the zero vector.
- The search agent's two checkers, one written for this run, accepted all four. The second refused all 7 corrupted copies
  in its self-test.
- The research harness's frozen certificate checker accepted each arc and refused each one offered as an (n, r−1)-arc. It
  passed its self-test on problem files for these four cells, refusing all 11 damaged copies for each.

## Not checked

- Whether the four arcs are new beyond the sources listed in `RESULT.md`; see the prior-art notes there.
