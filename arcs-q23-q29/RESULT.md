# Four (n,r)-arcs one point above the best values we found, in PG(2,23) and PG(2,29)

An (n,r)-arc in the projective plane PG(2,q) is a set of n points with at most r of them on any line; m_r(2,q) is the largest
n for which one exists. Lower bounds come from explicit arcs, so each file in `data/` proves its bound by itself.

| bound | previous value | where the previous value is | file |
|---|---|---|---|
| m_14(2,23) ≥ 293 | 291 | Braun 2019, Table 3 | `data/pg2_23_r14_n293.txt` |
| m_17(2,23) ≥ 362 | 361 | Braun 2019, Table 3 | `data/pg2_23_r17_n362.txt` |
| m_18(2,23) ≥ 388 | 387 | Braun 2019, Table 3 (387 is Braun's own construction) | `data/pg2_23_r18_n388.txt` |
| m_17(2,29) ≥ 454 | 453 | Dospayev, Zenodo, version 1.6 (12 December 2026), raising 452 | `data/pg2_29_r17_n454.txt` |

**Sources of the previous values.**
- M. Braun, "New lower bounds on the size of (n,r)-arcs in PG(2,q)", J. Combin. Des. 27 (2019) 682–687, arXiv:1808.02702
  (version 2), Table 3, "Lower and upper bounds on m_r(2,q) for 23 ≤ q ≤ 31". It lists 291, 361, 387 for q = 23 and 452 for
  q = 29, r = 17. For q = 23 it credits R. Daskalov and E. Metodieva (2011) and its own constructions.
- Braun's later update, arXiv:2106.05908 (2021), changes no q = 23 entry and no q = 29, r = 17 entry.
- A. Dospayev, "Twenty-nine new (n,r)-arcs in PG(2,q), q = 17, 23, 25, 27, 29, 31", Zenodo, doi:10.5281/zenodo.25132303
  (version 1.6, the latest on 28 December 2026). It gives m_17(2,29) ≥ 453 (previous 452) and, for q = 23, only a (195,10)-arc.
  Its GitHub repository (abylaydospayev/pg2q-arcs) lists nothing larger for these cells.

**How they were found.** Prescribe a collineation group, a subgroup of the stabiliser PGL(2,q) of a conic, of order 12, 8, 8
and 28 respectively. A tabu search over unions of its point orbits gets a few points short of the previous value; then a
point-level repair adds points one at a time and swaps points to empty over-full lines. The (388,18)-arc needed a variant
that, at each restart, forbids the points of a few rarely used lines. Every attempt to go one point further stopped at one or
two over-full lines.

**Status.**
- Two checkers included here accept all four. They share no code, and are copied unchanged from `../arcs/`.
- A third checker of our own, and the research harness's frozen certificate checker, also accept them.
- **Prior-art searches:**
  - the tables above;
  - Daskalov's 2024 tables for q = 29 and 31;
  - every Zenodo version of Dospayev's dataset and his GitHub repository;
  - Zenodo, GitHub and arXiv topic searches for PG(2,23) and PG(2,29);
  - a web search.

  These found nothing at or above these values. **Not searched:** MinT, zbMATH, MathSciNet and Google Scholar citation lists.
  "Above the best values we found" is not the same as new.
- Not reviewed by a mathematician.
