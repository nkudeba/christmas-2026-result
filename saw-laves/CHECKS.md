# Checks: self-avoiding walks on the Laves lattices

What each bound rests on, what checked it, and the output. Statements and proofs are in `RESULTS.md`.

## 1. Rerun for this package (from this folder)

Environment: Ubuntu 22.04 (WSL), g++ 11.4.0, Python 3.10.12 for `run_checks.sh`; Windows, Python 3.11.6 for `recheck_small.py`.

`bash run_checks.sh 4` (about 13 seconds):

```
== 1. check_cw on certs/
D31212-K10-H3-A4-plain       ACCEPTED: M x <= lambda x holds for all 13790 states (84085 steps, 0 refused); mu <= 57443779/10000000 = 5.7443779
D31212-K10-H3-A4             ACCEPTED: M x <= lambda x holds for all 12279 states (80429 steps, 9725 refused); mu <= 57432591/10000000 = 5.7432591
D33336-K16-H8-A4             ACCEPTED: M x <= lambda x holds for all 34566 states (76579 steps, 5067 refused); mu <= 5579119/2500000 = 2.2316476
D33336-K18-H8-A4-plain       ACCEPTED: M x <= lambda x holds for all 166776 states (344873 steps, 0 refused); mu <= 22335963/10000000 = 2.2335963
D33344-K20-H8-A4-plain       ACCEPTED: M x <= lambda x holds for all 200583 states (401364 steps, 0 refused); mu <= 21864649/10000000 = 2.1864649
D33344-K20-H8-A4             ACCEPTED: M x <= lambda x holds for all 106048 states (227843 steps, 13739 refused); mu <= 21833851/10000000 = 2.1833851
D33434-K18-H8-A4             ACCEPTED: M x <= lambda x holds for all 32111 states (67686 steps, 4230 refused); mu <= 21661161/10000000 = 2.1661161
D33434-K20-H8-A4-plain       ACCEPTED: M x <= lambda x holds for all 171934 states (334412 steps, 0 refused); mu <= 21668649/10000000 = 2.1668649
D33434-milestone             ACCEPTED: M x <= lambda x holds for all 32111 states (67686 steps, 4230 refused); mu <= 21661127/10000000 = 2.1661127
D3464-K14-H6-A4-plain        ACCEPTED: M x <= lambda x holds for all 44420 states (120040 steps, 0 refused); mu <= 28214213/10000000 = 2.8214213
D3464-K14-H6-A4              ACCEPTED: M x <= lambda x holds for all 38238 states (109040 steps, 6877 refused); mu <= 2817787/1000000 = 2.8177870
D4612-K9-H3-A4-plain         ACCEPTED: M x <= lambda x holds for all 7456 states (32443 steps, 0 refused); mu <= 47755659/10000000 = 4.7755659
D4612-K9-H3-A4               ACCEPTED: M x <= lambda x holds for all 6870 states (31364 steps, 2505 refused); mu <= 23864231/5000000 = 4.7728462
D488-K11-H3-A4-plain         ACCEPTED: M x <= lambda x holds for all 14181 states (58977 steps, 0 refused); mu <= 22802043/5000000 = 4.5604086
D488-K11-H3-A4               ACCEPTED: M x <= lambda x holds for all 13139 states (57337 steps, 4927 refused); mu <= 45593877/10000000 = 4.5593877
Dkagome-K16-H5-A4-plain      ACCEPTED: M x <= lambda x holds for all 78905 states (196430 steps, 0 refused); mu <= 14079021/5000000 = 2.8158042
Dkagome-K16-H5-A4            ACCEPTED: M x <= lambda x holds for all 51454 states (145653 steps, 20609 refused); mu <= 28120567/10000000 = 2.8120567
honeycomb-K24-H8-A4          ACCEPTED: M x <= lambda x holds for all 15442 states (28217 steps, 1749 refused); mu <= 3742443/2000000 = 1.8712215
square-K14-H6-A4             ACCEPTED: M x <= lambda x holds for all 4986 states (12415 steps, 716 refused); mu <= 5384067/2000000 = 2.6920335
== 2. independent checker on certs/
cross isomorphisms between different lattices: []
D31212-K10-H3-A4-plain       ACCEPTED: mu <= 57443779/10000000 = 5.7443779
D31212-K10-H3-A4             ACCEPTED: mu <= 57432591/10000000 = 5.7432591
D33336-K16-H8-A4             ACCEPTED: mu <= 22316476/10000000 = 2.2316476
D33336-K18-H8-A4-plain       ACCEPTED: mu <= 22335963/10000000 = 2.2335963
D33344-K20-H8-A4-plain       ACCEPTED: mu <= 21864649/10000000 = 2.1864649
D33344-K20-H8-A4             ACCEPTED: mu <= 21833851/10000000 = 2.1833851
D33434-K18-H8-A4             ACCEPTED: mu <= 21661161/10000000 = 2.1661161
D33434-K20-H8-A4-plain       ACCEPTED: mu <= 21668649/10000000 = 2.1668649
D33434-milestone             ACCEPTED: mu <= 21661127/10000000 = 2.1661127
D3464-K14-H6-A4-plain        ACCEPTED: mu <= 28214213/10000000 = 2.8214213
D3464-K14-H6-A4              ACCEPTED: mu <= 28177870/10000000 = 2.8177870
D4612-K9-H3-A4-plain         ACCEPTED: mu <= 47755659/10000000 = 4.7755659
D4612-K9-H3-A4               ACCEPTED: mu <= 47728462/10000000 = 4.7728462
D488-K11-H3-A4-plain         ACCEPTED: mu <= 45604086/10000000 = 4.5604086
D488-K11-H3-A4               ACCEPTED: mu <= 45593877/10000000 = 4.5593877
Dkagome-K16-H5-A4-plain      ACCEPTED: mu <= 28158042/10000000 = 2.8158042
Dkagome-K16-H5-A4            ACCEPTED: mu <= 28120567/10000000 = 2.8120567
honeycomb-K24-H8-A4          ACCEPTED: mu <= 18712215/10000000 = 1.8712215
square-K14-H6-A4             ACCEPTED: mu <= 26920335/10000000 = 2.6920335
== 3. damaged certificate
value of state 10703 lowered by 0.1%
check_cw:    REJECTED: 1 of 32111 states violate the inequality, first at 10703, worst ratio about 1.001000892
independent: REJECTED: (I) fails for 1 states (0 of them have a step without image)
== 4. lower bounds from the stored bridge counts
D31212-N16     lower/D31212-N16.fwd N 16: mu >= 53839201/10000000 = 5.3839201 ; both programs agree on all 128 counts
D33344-N34     lower/D33344-N34.fwd N 34: mu >= 21137769/10000000 = 2.1137769 ; both programs agree on all 252 counts
D33434-N35     lower/D33434-N35.fwd N 35: mu >= 20936333/10000000 = 2.0936333 ; both programs agree on all 975 counts
D3464-N25      lower/D3464-N25.fwd N 25: mu >= 1684219/625000 = 2.6947504 ; both programs agree on all 310 counts
D4612-N15      lower/D4612-N15.fwd N 15: mu >= 5552963/1250000 = 4.4423704 ; both programs agree on all 463 counts
D4612-N18      lower/D4612-N18.fwd N 18: mu >= 2794841/625000 = 4.4717456 ; both programs agree on all 571 counts
```

(D4612-N15 is an earlier, weaker bound for the kisrhombille lattice; N18 replaces it.)

`python recheck_small.py 4` (exact Python checker, all 19 certificates, 2 minutes 7 seconds): every certificate ACCEPTED with the same fraction as above,
last line `19 certificates, 0 rejected`.

Bridge recount with the independent counter for this package (`independent/irb.cpp`, then `independent/irbchk.py`):

```
N 15 classes 6 entries 463 equal True          (D4612, against lower/D4612-N15.fwd)
N 25 classes 6 entries 310 equal True          (D3464, against lower/D3464-N25.fwd)
  mu >= 2.6947504 exact inequality: True
```

## 2. The large certificates of the two upper-bound tables

These are not in the package (about 600 MB in total; see `RESULTS.md`). When they were made, each was checked by `check_cw`; the full output of each run and
its check is in `logs/NAME.log`, ending with the ACCEPTED line, for example

```
D33434-K30-H9-A4:  ACCEPTED: M x <= lambda x holds for all 6286145 states (13420271 steps, 1039095 refused); mu <= 21535751/10000000 = 2.1535751
D31212-K14-H4-A4:  ACCEPTED: M x <= lambda x holds for all 762388 states (5080701 steps, 748252 refused); mu <= 57017833/10000000 = 5.7017833
```

They were also checked by the independent checker `independent/chk.cpp` (16 of 16 accepted, with the same numbers of states, steps and refusals as `check_cw`),
but not by the Python checker, which is too slow for them. They were not rechecked for this package.

## 3. Independent referee (an AI agent, before this package was assembled)

A separate AI referee was asked to break the result. Summary of what it did:

- **Own checker, written before reading the authors' checkers**: `independent/chk.cpp`, from the proof and the file format only; all deciding arithmetic in exact integers.
  It names walks by the orbit of their first flag and their turns (not by the authors' code) and allows every short cut that rule 5 allows, a larger set than the
  authors' programs. **Result:** all 19 certificates in `certs/`, the 8 large plain ones and the 8 large headline ones accepted.
- **Own lattices**: `independent/lat.py` grows each Archimedean tiling from its vertex type with exact coordinates in Z[zeta_24], finds the periods, takes the dual,
  and verifies it as a map on the torus. All ten tables used (the eight Laves lattices, square, honeycomb) are isomorphic to its own, and no two are isomorphic to each other.
- **Proof**: read step by step (valid states, refusal, forgetting, blocked vertices, short cuts, symmetries, counting, start condition, statement (E), plain bounds); verdict correct.
  It read the statement of Theorem 1(i) of arXiv:1307.7132, not its proof.
- **Attacks**: 98 damaged copies of two certificates (a value lowered by 0.1%, swapped values, a repeated record, zero, negative, infinite or NaN values, a missing start
  state, a doubled denominator, a fraction smaller by 3e-7 or more): all rejected by both C++ checkers. A state removed, or one value lowered by 3e-6, was sometimes
  accepted, rightly (the smaller file is still a valid certificate, or the state had that much room). The Cairo certificate is rejected on five other lattices. Four
  certificates made with refusals are rejected under the plain rules.
- **Random walks**: 40,000 random doubly extendable walks of 40 steps on each of the eight lattices and the honeycomb were followed through the small certificates
  (12.2 million steps): never refused, never without an image.
- **Exact walk counts** from every vertex class with its own program: every certified bound lies above the resulting estimate of mu.
- **Lower bounds**: its own counter (`independent/irb.cpp`) recounted the irreducible bridges for D(3,4,6,4) (N = 25, all 310 counts equal) and D(3^3,4^2)
  (N = 34, all 252 equal), and the inequality was checked in exact fractions with its own vector. The Cairo (N = 35) and D(3,12^2) (N = 16) counts were recounted
  with the same independent program afterwards; all equal. The kisrhombille count at N = 18 was checked by the authors' two programs only.
- **Main open point**: the published values come from a thesis table, not from Alm's paper; the referee could not see either. Its estimates from exact counts agree
  with the quoted "Estimate" column to within 0.006 row by row, which identifies all rows except D(3,4,6,4) and D(3,6,3,6); if those two were exchanged, both new
  bounds would still be better than either old value.

## 4. Not checked

- Alm's paper and the thesis table were not seen by the referee; they were read once, in the thesis, by the authors.
- No formal verification of any program.
- No mathematician has reviewed this.
