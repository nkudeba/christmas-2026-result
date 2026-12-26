# Checks: bond percolation bounds

## What is checked, and by what

| check | program | what it establishes |
|---|---|---|
| exact certificate check | `check_cert.py` (Python; integers and fractions; shares no code with the search) | for every segment and patch: the patch is a piece of the lattice with all edges at interior vertices, the listed maps are symmetries, the budgets (b) hold, every Bernstein coefficient is upward via the flow file, and the end rows are the homogeneous model at p and a strictly sub/supercritical solved model |
| sweep against brute force | `brute_check.py` | the checker's partition sweep equals direct enumeration of all 2^E configurations on six small patches, exactly; lattice symmetries, type orbits and edge counts |
| range combination | `check_combine.py` | a bound checked in segment ranges counts only when the ranges cover every segment of one `cert.json` (same sha256) |
| independent referee program | written by a second AI agent from RESULTS.md and `cert.json` alone, before it opened `check_cert.py` or `subst2.c` (not included) | own lattices (face tracing gives the right vertex configurations and n_t), own sweep with integer lower/upper bounds, own integer max-flow over all non-crossing partitions (16,796 or 208,012 nodes), own Lemma 4 eta, exact budgets and ends; it ignores our flow files |
| forgery and damage tests | the referee, and again below | malformed or damaged certificates are refused |

## Results of the original run (flow files of the original computation, not included)

`check_cert.py` verdicts (`logs/original/CERTIFIED.txt`, per-segment logs in `logs/original/`):

    CERTIFIED EU lower p = 40873/100000 = 0.40873  cert.json sha256 969b33cbb16f7ecf
    CERTIFIED EU upper p = 43093/100000 = 0.43093  cert.json sha256 845101c04b50b87e
    CERTIFIED SS lower p = 403/1000 = 0.403  cert.json sha256 00c97853e0dad95e
    CERTIFIED SS upper p = 2127/5000 = 0.4254  cert.json sha256 094f1afa8fec1fed
    CERTIFIED SU lower p = 8553/20000 = 0.42765  cert.json sha256 6855822d3dd3107c
    CERTIFIED (ranges together cover segments 0..18) SU upper p = 22133/50000 = 0.44266  cert.json sha256 c90d016489f63e2a
    validation: TR lower 0.26795, TR upper 0.4332, TQ lower 0.4038, TQ upper 0.59498, HC lower 0.5465, HC upper 0.74887 (all CERTIFIED)

The `cert.json` files in `cert/` are byte-identical to the ones checked: their sha256 prefixes (computed for this package) are the ones printed above.

Referee program, on the same certificates:

| bound | segments | coefficients upward | smallest budget slack | verdict |
|---|---|---|---|---|
| (3^2,4,3,4) p_c >= 0.4030 | 0-7, all | 8 x 30 of 8 x 30 | 1.0e-4 | confirmed |
| (3^2,4,3,4) p_c <= 0.4254 | 0-7, all | 8 x 30 of 8 x 30 | 2.3e-4 | confirmed |
| (3^3,4^2) p_c >= 0.40873 | 0-5, all | 6 x 9 of 6 x 9 | 8.0e-7 (segment 1) | confirmed |
| (3^4,6) p_c <= 0.44266 | 0-18, all | 33 + 18 x 9, all | 5.2e-8 (segment 15, type h) | confirmed |
| (3^3,4^2) p_c <= 0.43093 | all 6 | all | | confirmed |
| (3^4,6) p_c >= 0.42765 | all 20 | all | | confirmed |
| six validation certificates | 96 segments | all | | confirmed (weak evidence: intervals 0.17-0.20 wide) |

The referee's own program agreed with direct enumeration on 5,984 values (12 random small patches). Lowering one delta of (3^2,4,3,4), segment 3, by 0.5% made 4 of
30 coefficients fail. Its checker review found two forgeries that an earlier `check_cert.py` accepted (a negative unit U, and m = -1 so that no flow was read); the
checker was repaired, the six real certificates never used these holes, and 14 damaged copies (changed delta, tripled flow amount, reversed move, solved end exactly
critical, uneven homogeneous end, renamed lattice, a terminal declared interior, an interior edge removed, a missing segment, two segments exchanged, a moved path row,
a patch used twice) were all refused. On the proof (RESULTS.md section 2) the referee found no false step and three presentation defects, all fixed in the text here
(rows not monotone; the non-affine map that makes the S edges one orbit; the order of the limits sigma, K, rho). It did not re-prove the cited theorems or check the
literature values. A test by linear programming at critical points of the triangular lattice found nothing against Lemma 2, but the referee called that test weak.

## Rerun for this package (from this folder)

Flow files are not included (about 600 MB for the six bounds). They were rebuilt here from `path.txt` with `regen.sh` (WSL, gcc), and checked with Windows Python 3.11 + numpy.
The rebuild is not bit-identical to the original run, so `regen.sh` writes a `cert.json` with the rebuilt deltas (same path, same end rows, same bound; new sha256).

`python -I brute_check.py .`

    lattice symmetries, type orbits and edge counts ok: TQ HC EU SS SH SU TR
      TR TR_0: 6 terminals, 12 edges, 129 partitions agree exactly
      SU SU_3: 6 terminals, 15 edges, 132 partitions agree exactly
      EU B1: 7 terminals, 13 edges, 356 partitions agree exactly
      SS B2: 7 terminals, 11 edges, 233 partitions agree exactly
      SH B3: 6 terminals, 8 edges, 80 partitions agree exactly
      HC B4: 6 terminals, 9 edges, 112 partitions agree exactly

`sh regen.sh SS_7_lower` (23 s, 56 MB of flows) then `python -I check_cert.py flows/SS_7_lower` (45 s):

    segment 0 ok: 30 flows, eta<=0.0e+00, 6 s
    ...
    segment 7 ok: 30 flows, eta<=0.0e+00, 47 s
    CERTIFIED SS lower p = 403/1000 = 0.403  cert.json sha256 c71f2a4437d0cb5c

`sh regen.sh SS_7_upper` then `python -I check_cert.py flows/SS_7_upper`:

    segment 7 ok: 30 flows, eta<=0.0e+00, 46 s
    CERTIFIED SS upper p = 2127/5000 = 0.4254  cert.json sha256 21b5165166b4f295

`sh regen.sh EU_10_lower` (4 min, 8 processes) then `python -I check_cert.py flows/EU_10_lower` (3 min):

    segment 5 ok: 9 flows, eta<=1.5e-07, 189 s
    CERTIFIED EU lower p = 40873/100000 = 0.40873  cert.json sha256 8c4b65287493facf

`sh regen.sh EU_10_upper` (4 min) then `python -I check_cert.py flows/EU_10_upper` (3 min):

    segment 5 ok: 9 flows, eta<=1.1e-08, 163 s
    CERTIFIED EU upper p = 43093/100000 = 0.43093  cert.json sha256 f95ed7bc957110c7

`sh regen.sh SU_18_upper 8 9` (one segment with the unit 10^-8, 41 s) then `python -I check_cert.py flows/SU_18_upper 8 9`:

    segment 8 ok: 9 flows, eta<=1.1e-03, 129 s
    VERIFIED segments 8..8 of 0..18 for SU upper p = 22133/50000 = 0.44266  cert.json sha256 89f7e1de85800f65

`python -I check_combine.py SU_18_upper logs/original` (combines the two logged ranges of the original run):

    CERTIFIED (ranges together cover segments 0..18) SU upper p = 22133/50000 = 0.44266  cert.json sha256 c90d016489f63e2a

Forgery tests on the rebuilt SS_7_lower certificate (all refused, as they should be):

    "U" negated                       -> AssertionError: units and end rows
    every "m" set to -1               -> AssertionError: every patch needs m >= 1
    one delta of segment 3 lowered by 1000 units -> AssertionError: segment 3 patch SS_7 coefficient 0: 1674 partitions violate
    python -O check_cert.py ...       -> refused: every check here is an assert, and python -O switches them off

Full logs of these reruns: `logs/package_rerun/`. So four of the six bounds were re-certified from this folder alone. Not rerun for this package: the full rebuild of
SU_18_lower and SU_18_upper (20 and 19 segments, about 40 s each to rebuild and 1-2 min each to check, 161-172 MB of flows; only segment 8 of SU_18_upper was redone)
and the validation certificates. For those the evidence is the original run and the referee's program above. `sh regen.sh NAME` followed by
`python -I check_cert.py flows/NAME` (or segment ranges in parallel, combined with `check_combine.py`) reruns any of them.
