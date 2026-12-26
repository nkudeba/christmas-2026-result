# Three (n,r)-arcs above the published lower bounds: (205,12) in PG(2,19), (222,14) and (168,11) in PG(2,17)

An **(n,r)-arc** in the projective plane PG(2,q) is a set of n points with at most r of them on any line. The largest
such n is written m_r(2,q). Equivalently, an (n,r)-arc is a projective [n,3,n−r] linear code over GF(q).

## Statement

| Plane | r | Our arc | Published lower bound (as read 25 Dec 2026) | Published upper bound | Code | Files |
|---|---|---|---|---|---|---|
| PG(2,19) | 12 | **205** points | 204 | 210 | [205,3,193]_19 | `data/pg2_19_r12_n205_A.txt` … `_E.txt` (five arcs) |
| PG(2,17) | 14 | **222** points | 221 | 225 | [222,3,208]_17 | `data/pg2_17_r14_n222.txt` |
| PG(2,17) | 11 | **168** points | 167 | 171 | [168,3,157]_17 | `data/pg2_17_r11_n168.txt` |

So m_12(2,19) ≥ 205, m_14(2,17) ≥ 222 and m_11(2,17) ≥ 168, one point above each lower bound in the table below.
All three codes meet the Griesmer bound (e.g. 193 + ⌈193/19⌉ + ⌈193/361⌉ = 205), so their minimum distance is optimal for their length and dimension.

For PG(2,19), r = 12 there are **five pairwise inequivalent** (205,12)-arcs (A–E): their projective invariants differ
(secant distribution together with the multiset of point types; computed by `check_arcs.py`). For PG(2,17), several
runs gave 8 different (168,11)-arcs and 14 different (222,14)-arcs, but within each size all have the same invariants, so
they may all be one arc up to equivalence; one representative of each is included.

## Reference values and prior work

- S. Ball, *Table of bounds on three dimensional linear codes or (n,r) arcs in PG(2,q)*,
  http://web.mat.upc.edu/simeon.michael.ball/codebounds.html (page dated 14 December 2026, read 25 December 2026).
  Cells: q=19, r=12: 204…210; q=17, r=14: 221…225; q=17, r=11: 167…171.
- 204 in PG(2,19), r=12: M. Braun, A. Kohnert, A. Wassermann, "Construction of (n,r)-arcs in PG(2,q)",
  *Innov. Incidence Geom.* 1 (2005) 133–141 (prescribed automorphism groups); listed in R. Daskalov and A. Wassermann,
  "The best known (n,r)-arcs in PG(2,19)" (linked from Ball's table).
- 221 in PG(2,17), r=14: an arc attributed to R. Daskalov in R. Daskalov and A. Wassermann, "The best known (n,r)-arcs in
  PG(2,17)" (linked from Ball's table); its original publication was not identified.
- 167 in PG(2,17), r=11: M. Braun, "New lower bounds on the size of (n,r)-arcs in PG(2,q)", *J. Combin. Des.* (2019),
  arXiv:1808.02702.
- Upper bounds 210, 225 and 171: R. Daskalov, "On the maximum size of some (k,r)-arcs in PG(2,q)", *Discrete Math.* 308 (2008)
  565–570, m_r(2,q) ≤ (r−1)q + r − (q+3)/2 for prime q ≤ 29 and r > (q+3)/2.
- A recent machine-search data set, A. Dospayev, "Twenty-nine new (n,r)-arcs in PG(2,q), q = 17, 23, 25, 27, 29, 31",
  Zenodo, doi:10.5281/zenodo.25010037 (version 1.6, December 2026), improves other cells; its only PG(2,17) entry is
  m_8(2,17) ≥ 115 and it has nothing for PG(2,19) (record metadata read, files not downloaded).

## How the arcs were found

By computer search in two steps. First, for many subgroups G of PGL(3,q), an exact branch-and-bound search (with a Lagrangian
bound) or a tabu search over unions of G-orbits found the largest G-invariant arcs; for these cells the best symmetric arcs
reach the table value or fall one to three points short. Second, a point-level tabu repair without any symmetry: add one to three
points to such a symmetric arc and swap single points until no line carries more than r points. The (205,12)-arcs came from
the 204- and 203-point optima of groups of orders 6, 8, 12 and 24; the PG(2,17) arcs from 165- to 221-point orbit unions of
small subgroups of PGL(3,17) (orders 3 to 16; the included two from a group of order 4 fixing a conic). The search programs are not included; the point lists are, and
they are all that is needed to check the claims.

## Status

Verified by computer (see `CHECKS.md`): two independent checkers in this folder, and earlier by three further programs and a frozen
certificate checker. Not reviewed by a mathematician. Prior-art searches (Ball's table and the papers it links, Zenodo, GitHub
issues and repositories, arXiv, OpenAlex, web search; **not** zbMATH, MathSciNet or Google Scholar) found no arc of these sizes,
which does not prove that none has been published: Ball's table is known to lag behind recent results.
