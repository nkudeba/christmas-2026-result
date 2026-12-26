# Checks: arcs

## What is claimed

Each file in `data/` is a set of n distinct points of PG(2,q) with at most r points on every line, for
(q,r,n) = (19,12,205) (five files A–E), (17,14,222) and (17,11,168); and the five (205,12)-arcs are pairwise inequivalent.

## Checkers in this folder (pure Python 3, no packages, run from this folder)

1. **`check_arcs.py`** builds PG(2,q) over the prime field itself (inverses by brute force), reads each file, checks coordinates,
   non-zero vectors and distinctness, counts the arc points on all q²+q+1 lines, checks size and maximum, and the two
   double-counting identities Σ k·t_k = n(q+1) and Σ k(k−1)·t_k = n(n−1). It then computes projective invariants (secant
   distribution and multiset of point types) of the five (205,12)-arcs and requires them all different, and runs a self-test:
   each arc with one point added on a full line must be refused.
2. **`check_pairs.py`**, a different method sharing no code with the first: it never lists the lines, but computes the line through
   every pair of arc points (cross product, inverses by `pow(c, -1, q)`), requires every pair count to be a triangular number
   k(k−1)/2 and reads off the largest collinear set.

Output of `python check_arcs.py` (Python 3.11.6, Windows; about 1 s):

```
PASS q=17 r=11 n=168 max line=11 lines=307 secant distribution {0: 3, 2: 8, 3: 4, 7: 2, 8: 15, 9: 51, 10: 61, 11: 163}  (pg2_17_r11_n168.txt)
PASS q=17 r=14 n=222 max line=14 lines=307 secant distribution {0: 4, 8: 1, 9: 2, 10: 7, 11: 12, 12: 43, 13: 80, 14: 158}  (pg2_17_r14_n222.txt)
PASS q=19 r=12 n=205 max line=12 lines=381 secant distribution {0: 2, 1: 3, 2: 11, 3: 1, 9: 21, 10: 65, 11: 103, 12: 175}  (pg2_19_r12_n205_A.txt)
PASS q=19 r=12 n=205 max line=12 lines=381 secant distribution {0: 4, 2: 9, 3: 4, 8: 2, 9: 21, 10: 68, 11: 91, 12: 182}  (pg2_19_r12_n205_B.txt)
PASS q=19 r=12 n=205 max line=12 lines=381 secant distribution {0: 4, 2: 9, 3: 4, 8: 1, 9: 25, 10: 62, 11: 95, 12: 181}  (pg2_19_r12_n205_C.txt)
PASS q=19 r=12 n=205 max line=12 lines=381 secant distribution {0: 2, 1: 3, 2: 11, 3: 1, 9: 21, 10: 65, 11: 103, 12: 175}  (pg2_19_r12_n205_D.txt)
PASS q=19 r=12 n=205 max line=12 lines=381 secant distribution {0: 4, 2: 9, 3: 4, 9: 31, 10: 50, 11: 105, 12: 178}  (pg2_19_r12_n205_E.txt)
PASS 5 (205,12)-arcs in PG(2,19) have 5 different invariants: pairwise inequivalent
PASS self-test: 7 of 7 corrupted arcs (one point added on a full line) refused
ALL CHECKS PASSED
```

(A and D have the same secant distribution but different multisets of point types.)

Output of `python check_pairs.py`:

```
PASS q=17 r=11 n=168 largest collinear set 11, lines with >= 2 points 304 -> pg2_17_r11_n168.txt
PASS q=17 r=14 n=222 largest collinear set 14, lines with >= 2 points 303 -> pg2_17_r14_n222.txt
PASS q=19 r=12 n=205 largest collinear set 12, lines with >= 2 points 376 -> pg2_19_r12_n205_A.txt
PASS q=19 r=12 n=205 largest collinear set 12, lines with >= 2 points 377 -> pg2_19_r12_n205_B.txt
PASS q=19 r=12 n=205 largest collinear set 12, lines with >= 2 points 377 -> pg2_19_r12_n205_C.txt
PASS q=19 r=12 n=205 largest collinear set 12, lines with >= 2 points 376 -> pg2_19_r12_n205_D.txt
PASS q=19 r=12 n=205 largest collinear set 12, lines with >= 2 points 377 -> pg2_19_r12_n205_E.txt
```

Both exit with code 0.

## Earlier checks (summary; those programs are not included)

- The search agent's own checker (field arithmetic written from scratch, every line counted) and a second checker of its own
  (lines from pairs of points, both counting identities) passed all 27 arcs found (the 5 of size 205 in PG(2,19) here, 14 of size 222 and
  8 of size 168 in PG(2,17)); the first (205,12)-arc was correctly refused when tested as an (n,11)-arc.
- A third program, written by a separate agent before it read the search code, confirmed the first (205,12)-arc (205 distinct points,
  all 381 lines, largest secant 12, both identities, and a recount through pairs of points) and the first (222,14)-arc
  (222 distinct points, at most 14 on each of the 307 lines, both identities).
- The three arc records were also checked by a frozen certificate checker of the research harness's verification layer; it
  accepted the three point sets, refused a tampered arc and an arc offered for the wrong parameters, and passed its self-test on a
  conic with 11 damaged copies refused.
- The search also reproduced the table values of many closed and open cells (for example the closed cells (20,2), (172,10),
  (191,11) in PG(2,19) and (18,2), (28,3), (52,4), (65,5), (120,8), (231,15) in PG(2,16)) and found nothing above the table
  in any other open cell of PG(2,11), PG(2,13), PG(2,16), PG(2,17) or PG(2,19). Tries to extend the arcs to 206, 223 and 169 failed.

## Prior-art search (summary)

Ball's table was read on 25 December 2026 (page dated 14 December 2026) and the papers behind each cell were traced (see
`RESULT.md`). Searches of Zenodo (its records API, by topic words, every hit read), GitHub issues and repositories (by topic),
arXiv (abstracts, "(n,r)-arcs"), OpenAlex (2022 onward) and the web found no arc of size 205 in PG(2,19) with r=12, or of sizes
222 (r=14) or 168 (r=11) in PG(2,17), and no corresponding codes. Not searched: zbMATH (refused access), MathSciNet, Google
Scholar, ResearchGate, GitHub code search. The table is known to lag (the December 2026 Zenodo arcs are not in it), so a recent
result could have been missed. Queries used only topic words and public table values, never our sizes or points.

## Not checked

No mathematician has reviewed these results. Equivalence of the 8 (168,11)-arcs among themselves, and of the 14 (222,14)-arcs,
was not decided (equal invariants do not prove equivalence).
