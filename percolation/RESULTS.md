# Rigorous bounds for bond percolation on (3^3,4^2), (3^2,4,3,4) and (3^4,6)

Status: six bounds, each certified by an exact checker (integers and fractions) and confirmed by a second, independently written program.
The argument (section 2) was written and checked by AI agents only. **Not reviewed by a mathematician.**

## 1. Certified bounds

"Certified" means that `python -I check_cert.py <folder>` accepted every segment of the certificate: exact integers and fractions, no code shared with the
floating-point search. Section 2 has the proof that such a certificate gives the bound.

| lattice | published lower | **certified lower** | **certified upper** | published upper | numerical estimate (not a proof) |
|---|---|---|---|---|---|
| (3^3,4^2) | 0.3472 | **0.40873** | **0.43093** | 0.5 | 0.41964 |
| (3^2,4,3,4) | 0.3472 | **0.403** | **0.4254** | 0.5 | 0.41414 |
| (3^4,6) | 0.3472 | **0.42765** | **0.44266** | 0.5418416 (implied), 0.5526 (stated) | 0.43431 |

Checker verdicts on the original certificates (with the flow files of the original run; `logs/CERTIFIED.txt`):

    CERTIFIED EU lower p = 40873/100000 = 0.40873  cert.json sha256 969b33cbb16f7ecf
    CERTIFIED EU upper p = 43093/100000 = 0.43093  cert.json sha256 845101c04b50b87e
    CERTIFIED SS lower p = 403/1000 = 0.403  cert.json sha256 00c97853e0dad95e
    CERTIFIED SS upper p = 2127/5000 = 0.4254  cert.json sha256 094f1afa8fec1fed
    CERTIFIED SU lower p = 8553/20000 = 0.42765  cert.json sha256 6855822d3dd3107c
    CERTIFIED (ranges together cover segments 0..18) SU upper p = 22133/50000 = 0.44266  cert.json sha256 c90d016489f63e2a

All six were also accepted by a referee's own program (own lattices, own sweep, own max-flow; it ignores our flow files), on every segment. See `CHECKS.md`.

Lattice codes: EU = (3^3,4^2) (elongated triangular), SS = (3^2,4,3,4) (snub square), SU = (3^4,6) (snub hexagonal); TR, TQ, HC are the validation lattices below.

**Validation on solved lattices** (same two programs, patches with 8 terminals, so wide intervals). Every bound is on the right side:

| lattice | known p_c | certified lower | certified upper |
|---|---|---|---|
| triangular | 0.347296 | 0.26795 | 0.4332 |
| square | 0.5 | 0.4038 | 0.59498 |
| honeycomb | 0.652704 | 0.5465 | 0.74887 |

**What is in this folder and what is not.** `cert/<NAME>/cert.json` holds everything the checker needs except the flow files: the rational path, the patches with their
symmetries and the integers delta. `cert/<NAME>/path.txt` is the path alone. The flow files (one per Bernstein coefficient) take about 56 MB (SS_7_lower, SS_7_upper),
77-78 MB (EU_10_lower, EU_10_upper), 161 MB (SU_18_upper) and 172 MB (SU_18_lower), about 600 MB for the six bounds, plus 2-6 MB for each validation certificate.
They are **not included**. `regen.sh` rebuilds them from `path.txt` with `subst2.c` (section 3).

## 0. Prediction (written before any program was run)

Method chosen: *differential substitution*. Move the edge weights along a path from the homogeneous model on L to an exactly solved model on the same vertex set
(Z^2 at 1/2, or an isoradial model). At every point of the path the direction of motion must be stochastically increasing on the connection partitions of a finite patch R.
That is a finite linear program / max-flow on the lattice of non-crossing partitions of the terminals of R. Patches may overlap, because the moves are infinitesimal;
this is the difference from the classical one-step substitution method.

| lattice | known bounds | numerical estimate | predicted certified interval | outcome |
|---|---|---|---|---|
| (3^3,4^2) | 0.3472 .. 0.5 | 0.41964 | 0.412 .. 0.427 | 0.40873 .. 0.43093 |
| (3^2,4,3,4) | 0.3472 .. 0.5 | 0.41414 | 0.405 .. 0.423 | 0.4030 .. 0.4254 |
| (3^4,6) | 0.3472 .. 0.5418 | 0.43431 | 0.420 .. 0.450 | 0.42765 .. 0.44266 |

## 2. The argument

### 2.1 Setting

L is one of the three lattices, drawn on the vertex set Z^2. (Every vertex of an Archimedean lattice looks the same, so L is
vertex-transitive.) E is its edge set, sometimes with extra "auxiliary" edges that have weight 0 in L. Edges have types t. Gamma ~ Z^2 is a
group of period translations; n_t is the number of type-t edges per period cell. G is a group of type-preserving automorphisms that contains
Gamma with finite index, normalises it, and **acts transitively on the edges of each type**. A weight vector w = (w_t) gives the product
measure P_w in which a type-t edge is open with probability w_t. "Percolates" means: an infinite open cluster exists almost surely
(probability 0 or 1 by ergodicity).

`check_cert.py: check_counts` verifies n_t, that the listed maps are automorphisms, and that each type is one orbit.

| code | lattice | types (n_t) | period |
|---|---|---|---|
| EU | (3^3,4^2) | H horizontal (2), V square rows (1), S slanted (2) | (1,0),(0,2) |
| SS | (3^2,4,3,4) | s edges of Z^2 (8), d diagonals (2) | (2,0),(0,2) |
| SU | (3^4,6) | h hexagon (6), t triangle with no hexagon neighbour (6), m between two hexagon-adjacent triangles (3) | (7,0),(4,1) |
| TR, TQ, HC | validation: triangular; square inside triangular; honeycomb inside Z^2 | | |

Removing the m edges from (3^4,6) leaves (3,4,6,4): each m edge separates two triangles whose union becomes a square with sides h,t,h,t.
The S edges of (3^3,4^2) form one orbit, but not under a map that is affine in the Z^2 drawing: the map (x,y) -> (-x + c(y), y), with c(y) the number of triangle rows
below y, joins the two affine orbits and normalises Gamma.

A **patch** R is a finite subgraph with interior vertices I(R), all of whose edges belong to R, and terminals T(R). The state of R is the
partition of T(R) by connection inside R. pi <= sigma means sigma is coarser. For edge weights u on R let P_u be the law of the partition and

  D_e(u) = d P_u / d u_e = P_u( . | e open) - P_u( . | e closed).

A signed measure mu on partitions is **upward** if mu(all) = 0 and mu(A) >= 0 for every up-set A. These measures form a closed convex cone. If
mu = nu1 - nu2 for probability laws, upward means that nu1 stochastically dominates nu2. Moving nonnegative mass from a partition to a coarser one is upward.

### 2.2 Lemma 1 (finite substitution)

*Let Lambda be a finite-index sublattice of Gamma so sparse that the translates R + lambda are vertex-disjoint. Change the edge weights in
each R + lambda in the same way, from u to u', and nothing else. If P_{u'} - P_u is upward, then "percolates" is preserved from u to u'.*

Proof. Given the states of all R + lambda and the edges outside them, whether an infinite cluster exists is determined, and it is increasing in
both: an infinite cluster has infinitely many vertices, each patch has boundedly many, and a cluster can leave a patch only through its
terminals, so the cluster is infinite iff it is infinite after every patch is replaced by the partition of its terminals. The patches are
independent of each other and of the outside. By Strassen's theorem on a finite poset, couple each patch state under u below its state under u',
independently over lambda. QED

### 2.3 Lemma 2 (path)

*Let w(s), 0 <= s <= 1, be piecewise linear with all weights in [tau, 1-tau], tau > 0. Suppose that on each linear piece there are patches R_i
and numbers delta_{i,e} (e in R_i) with*
*(a) sum_e delta_{i,e} D_e(w(s)) is upward for every s in the piece and every i;*
*(b) sum_i sum_{e in R_i of type t} delta_{i,e} <= n_t dw_t/ds for every type t.*
*Then there is K such that for all small rho > 0: if w(0) + rho percolates, then w(1) + rho e^K percolates (rho added to every edge weight).*

Proof. *Symmetrisation.* Let Lambda = N Gamma with N large, so that Lambda is normal in G and Lemma 1 applies to gR for each g in G. For g in G/Lambda
let M_{g,eps} add eps delta_e/|G/Gamma| to the weight of g lambda e for all lambda in Lambda, e in R. After all g have been used once, an edge f of
type t has gained (eps/|G/Gamma|) sum_{e of type t} delta_e #{g in G : ge = f} = eps (|Stab f|/|G/Gamma|) sum_{e of type t} delta_e. G/Gamma acts
transitively on the n_t classes of type-t edges and Gamma acts freely on edges, so |Stab f| = |G/Gamma|/n_t. The gain is
(eps/n_t) sum_{e of type t} delta_e, and by (b) the gains of all patches together are at most eps dw_t/ds. Raising weights further is always allowed.

*Strictness.* Let A be an up-set of partitions whose event is not constant on configurations of R. By Russo's formula sum_e D_e(w)(A) is the
derivative of P(A) when all weights grow together. It is positive for weights in (0,1), and by compactness it is >= c0 > 0 for all such A and all
weights in [tau/2, 1-tau/2]. If the event is constant, every D_e(A) = 0.

*Steps.* Run u(s) = w(s) + rho e^{Ks}, that is, use delta_e + kappa with kappa = C rho e^{Ks}. Moving the base point from w(s) to a point at
distance O(rho + eps) changes sum delta_e D_e(A) by at most C'(rho e^{Ks} + eps), and the finite step differs from its linear part by O(eps^2).
The extra kappa contributes at least kappa c0. Fix C with C c0 >= 2C', then K large enough that the extra direction kappa fits into the
derivative K rho e^{Ks} of the added term, then rho small enough that u stays in [tau/2, 1-tau/2], then eps small compared with rho. Every one of the
finitely many moves then satisfies the hypothesis of Lemma 1 exactly. QED

Patches of different moves may overlap: the moves are done one after another. That is the difference from the classical substitution method.

### 2.4 Lemma 3 (strictly subcritical is an open condition)

*Let w be periodic weights whose clusters have exponentially decaying size, on a locally finite periodic graph; edges of weight 0 may be present.
Then some r > 0 exists such that w + r (added to every weight, the zero ones included) does not percolate.*

Proof. For a finite set S containing v let phi_w(v,S) = sum over edges xy with x in S, y not in S of w_{xy} P_w(v <-> x inside S). By exponential decay, for each of
the finitely many vertex classes there is a box S_v with phi_w(v,S_v) <= 1/2. phi is a polynomial in finitely many weights, so phi <= 3/4
persists for w + r with r small. If v is joined to distance k*l, where l bounds the reach of all S_v, explore the cluster C of v inside S_v: some
open edge xy leaves S_v with x in C, and y is joined to distance (k-1)l from itself off C. The edges off C and xy are independent of C, so the
probability is at most (3/4)^k (Duminil-Copin and Tassion, Comm. Math. Phys. 343 (2016) 725-745, use the same iteration). QED

### 2.5 Theorem (what a certificate proves)

*Let a certificate consist of rational rows w^0, ..., w^M in the order of the path (not monotone in general), with weights in (0,1) except that some may be 0 at one end row.*

**Lower bound.** *If w^0 = p on L (auxiliary edges 0), (a) and (b) hold on every segment, and w^M is strictly subcritical, then p <= p_c(L).*
Proof. Fix small sigma first, take K = K(sigma), then rho small depending on sigma, and apply Lemma 2 on [sigma, 1-sigma], where all weights are bounded away from 0 and 1.
As rho -> 0 and then sigma -> 0 the end w(1-sigma) + rho e^K tends to w^M, so by Lemma 3 it does not percolate. Hence w(sigma) + rho does not percolate.
It dominates L at p - O(sigma), so p - O(sigma) <= p_c(L). (If no weight vanishes at an end, sigma = 0 works.) QED

**Upper bound.** *If w^0 is strictly supercritical, (a) and (b) hold, and w^M = p on L, then p >= p_c(L).*
Proof. Suppose p < p_c(L). L is vertex-transitive, so clusters of L at p decay exponentially (sharpness: Menshikov; Aizenman and Barsky;
Duminil-Copin and Tassion, cited above, for every locally finite infinite transitive graph). By Lemma 3 the points w(1-sigma) + rho e^K do not
percolate for small sigma, rho. By Lemma 2 neither does w(sigma) + rho, but that is within O(sigma) of a strictly supercritical model: a contradiction. QED

No planar duality is used, and neither is planarity of the patches.

### 2.6 The solved models

**Z^2 at 1/2** (H. Kesten, Comm. Math. Phys. 74 (1980) 41-59). Bond percolation on Z^2 has exponential decay for s < 1/2 and percolates for s > 1/2. Used for
(3^2,4,3,4) with d = 0. The end row has s = 1/2 -+ 2/10000. For the upper bound d >= 0 only helps.

**Isoradial models** (G. Grimmett and I. Manolescu, *Bond percolation on isoradial graphs: criticality and universality*, Probab. Theory Related
Fields 159 (2014) 273-327, arXiv:1204.0505, Theorem 3.2, read in the arXiv version). G is planar, drawn with straight edges, and every bounded
face is inscribed in a circle of radius 1 whose centre is inside the face. theta_e is the angle that e subtends at that centre and
p_e/(1-p_e) = sin((pi-theta_e)/3)/sin(theta_e/3). *If G has the bounded-angles property (all theta_e in [c, pi-c]) and the square-grid property, then for
every eps > 0 the weights p_e - eps give exponential decay of cluster size (part c), and p_e + eps give an infinite cluster (part e).* Section 4.3.2 there
proves the square-grid property for every isoradial embedding of a connected periodic planar graph. Weights strictly below (above) a canonical triple are dominated by
p_e - nu (dominate p_e + nu), with nu the smallest gap. Two embeddings are used.

- *(3,4,6,4)*, end of the (3^4,6) paths. Regular hexagons, triangles and rectangles, all of circumradius 1: theta_h = pi/3 (hexagon), theta_t = 2pi/3
  (triangle), and a rectangle with sides h, t has theta_h + theta_t = pi. All faces contain their centres, two angles occur, the graph is periodic
  and connected. The formula gives h = sin(2pi/9)/(sin(2pi/9)+sin(pi/9)) = 1 - 2 sin(pi/18) = 0.652703... and t = 2 sin(pi/18) = 0.347296..., the root in
  (0,1) of 3q - q^3 - 1 = 0. That polynomial increases on (0,1), so the checker decides h < 1 - q or h > 1 - q, and the same for t, by its sign.
- *(3^3,4^2)* with angles theta_H, theta_V = pi - theta_H, theta_S = pi - theta_H/2, for any theta_H in (0, pi). Rows of rectangles alternate with rows of isosceles
  triangles, all inscribed in unit circles. The triangles are acute, so all centres are inside the faces. Three angles occur, all in (0, pi). The formula
  gives H + V = 1 (rectangle) and H + 2S - H S^2 = 1 (the star-triangle condition, because the angles of the triangle sum to 2pi). Conversely each H in
  (0,1) occurs. If H + V < 1 and H + 2S - H S^2 < 1, raise H slightly to a critical triple that is larger in all three coordinates, so (H,V,S) is
  strictly subcritical. With both signs reversed it is strictly supercritical. The checker tests these two rational inequalities.

### 2.7 Checking (a) on a whole segment

On a segment put w_t(z) = mid_t + z h_t, -1 <= z <= 1. For an edge e and a configuration f of the other edges, D_e moves the mass
m_f(z) = product over f of w or 1-w from the partition with e closed to the coarser one with e open. So sum_e delta_e D_e has polynomial
coefficients of degree at most |E(R)|-1 in z.

**Lemma 4.** *Let x_e = |h_e|/min(mid_e, 1-mid_e) < 1, and let J m_f be the interpolant of m_f at m+1 equally spaced points of [-1,1]. Then
|m_f - J m_f| <= eta m_f with eta = (2/m)^{m+1} (m!/4) e_{m+1}(x) prod_e (1+x_e)/(1-x_e), where e_{m+1} is the elementary symmetric polynomial. If m >= |E(R)|-1, eta = 0.*
Proof. m_f(z) = m_f(0) prod(1 + y_e z) with |y_e| <= x_e. So |m_f^{(m+1)}|/(m+1)! <= m_f(0) e_{m+1}(x) prod(1+x_e), and m_f(z) >= m_f(0) prod(1-x_e). The nodal
polynomial of m+1 points with spacing 2/m is at most (2/m)^{m+1} m!/4 in absolute value. QED

**Consequence.** If the interpolant of sum_e delta_e D_e is upward on the segment, then so is sum_e (delta_e + eta|delta_e|) D_e. The difference is
sum_e sum_f [delta_e (m_f - J m_f) + eta |delta_e| m_f] (move from e closed to e open), and every bracket is >= 0. The interpolant is upward on the whole
segment if its m+1 Bernstein coefficients are, because these are combined with nonnegative weights. Budget (b) is charged with delta_e + eta|delta_e|.

**Certificate for one coefficient c.** A list of moves (pi, sigma, amount > 0) with sigma coarser than pi has a divergence d. If d <= c at every partition except the
finest one, and c has total mass 0, then c - d moves mass out of the finest partition only. So c - d is upward, d is upward, and c is upward. The moves are listed up to the
symmetry group of the patch: c is invariant because delta is constant on orbits, and averaging the moves over the group gives an invariant list.
A partition that the patch cannot realise has c = 0 and is allowed as an intermediate station.

### 2.8 What is computed twice

- `subst2.c` (C, floating point) finds the path, the delta and the flows. Nothing it says is trusted.
- `check_cert.py` (run with `python -I`) shares no code with it: own lattice definitions, own sweep over partitions in exact integers (base 2^28 limbs
  with asserted bounds), own Bernstein matrix and eta in fractions, own test of every move. It rejects if any partition, any budget or any end condition fails,
  and it refuses to run under `python -O`.
- `brute_check.py` compares that sweep with direct enumeration of all 2^|E| configurations on six small patches.
- A referee wrote a third program from this text and `cert.json` alone (summary in `CHECKS.md`).

## 3. How to recheck

From this folder, with gcc and Python 3 (a POSIX shell; WSL works) for the rebuild, and Python 3 with numpy for the check:

    python -I brute_check.py .                 # the checker's sweep against direct enumeration (seconds)
    sh regen.sh SS_7_lower                     # rebuild the flows of one certificate into flows/SS_7_lower (about 25 s on 8 cores, 56 MB)
    python -I check_cert.py flows/SS_7_lower   # exact check of all segments (about 45 s)

`regen.sh NAME [first last]` compiles `subst2.c`, rebuilds the flows of every segment from `cert/NAME/path.txt` (one process per segment, `regen_cmds.py` prints
the commands), and writes `flows/NAME/cert.json`: the original `cert.json` with the deltas printed by the rebuild (`regen_cert.py`). The rebuild is not bit-identical to the
original run (the cut pool of the solver differs, and a delta can round one unit differently), so the rebuilt flows fit the rebuilt deltas only; the path, the patches and the
end rows, which fix the bound, are unchanged. `python -I check_cert.py DIR a b` checks segments a..b-1 only, and `python -I check_combine.py NAME LOGDIR` prints a bound only when the ranges
logged in LOGDIR cover all segments of the same `cert.json` (its sha256 is printed). For `SU_18_upper` (segments 8, 11, 13) and `SU_18_lower` (segments 17, 19) the delta unit
is 10^-8 (environment variable `UNIT=1e8`, set by `regen_cmds.py`); `cert.json` holds the other deltas of these two times 10. The checker's verdict does not depend on
how the flows were made: a wrong flow or a wrong delta is rejected.

Delete `flows/` afterwards. The outputs of these commands for this package (four of the six bounds rebuilt and re-certified) are in `CHECKS.md` and `logs/package_rerun/`.

## 4. Known bounds and where they were read

- (3^3,4^2) and (3^2,4,3,4): 0.3472 < p_c < 0.5. J. C. Wierman and R. Parviainen, *Ordering bond percolation critical probabilities*, U.U.D.M. Report 2002:44 (Uppsala),
  manuscript of 28 May 2003, Table 1; the same intervals are in R. Parviainen's thesis (Uppsala 2004), Table 4.2. These were read second-hand, from a summary made during
  the work, not from the documents themselves.
- (3^4,6): [0.3472, 0.5526] in the thesis table. The upper bound 0.5418416 follows from Hernandez's bound for (3,4,6,4) (Zenodo record 25114722) and the inclusion
  (3,4,6,4) in (3^4,6). Same source.
- Numerical estimates 0.419640, 0.414138, 0.434306 (R. Parviainen, *Estimation of bond percolation thresholds on the Archimedean lattices*, J. Phys. A 40 (2007)) are not proofs.
  They are used here only as a sanity check.
- Searches of Zenodo, arXiv (titles and listings) and GitHub issues of public problem registries found no rigorous bounds for these three lattices newer than the above.
  A failed search is not an absence.
- **Open lead, unread:** Henry Chen and John C. Wierman, "Improvements on the Bounds of Percolation Threshold for Archemedian Lattices of Degree 5", conference abstract
  (https://www.math.fau.edu/combinatorics/abstracts/chen-henry-57-access.pdf, probably the 57th Southeastern International Conference on Combinatorics, Graph Theory and
  Computing, 2026). It describes a "dual stage substitution method" for Archimedean lattices with vertices of degree at least five. Search extracts suggest site percolation,
  but that is not settled, and no numbers were seen. If it is about bond percolation it covers exactly these three lattices, and the comparison above may be out of date.
  Somebody must read it before any claim of priority.

## 5. What failed or was dropped

- **phi_p(S) < 1** was not run: its deficit decays like (log n / n)^(3/4), and published runs with n about 15 stop near 95% of p_c.
- **One long hexagon chord as an extra auxiliary edge for (3^4,6)**: the path is shorter but the bounds were worse (about 0.389 / 0.526 with 10 terminals).
- **Triangular end model for (3^4,6)** (hub vertices filled in, 12 terminals): 0.4094 / 0.4588 in floating point, worse than the (3,4,6,4) end with 18 interior vertices.
- **Several small patches together** gained little over one patch. The number of terminals decides.
- **Constant delta on a segment costs a first-order amount**: the certified values are 0.001 to 0.003 worse than the floating-point path values. Delta that varies linearly
  on each segment, or more segments, would recover part of it.
- **Errors that the exact checker caught** (nothing wrong was accepted): an end model of the (3^3,4^2) paths entered slightly above criticality (rejected, "solved end"; the
  path was moved to H = 0.4698, V = 0.5298, S = 0.28400); a validation certificate whose flow files came from two different paths after an interrupted run; two validation
  certificates whose auxiliary weight was not exactly 0 at the homogeneous end; the first `SU_18_upper` certificate, whose segments 8, 11 and 13 had less floating-point slack
  than the cost of rounding delta (recomputed with the unit 10^-8; the search now tests the rounded budget). `SU_18_lower` needed the same repair of segment 17, and segment 19
  was recomputed after damaged flow files (from a restart) were refused. The checker was not changed for any of these.
- A referee forged two certificates of false bounds that an earlier version of the checker accepted (a negative unit U; m = -1, so that nothing was checked). Both are refused
  by the version here, and so is `python -O`. The six certificates never used these holes and pass the repaired checker.

## 6. What is not proved

- Nothing here is a threshold value. The numerical estimates stay unproved.
- The bounds are not claimed to be best possible for the method. Larger patches or finer segments would improve them.
- The argument of section 2 was written by one AI agent and checked by a second; no person has read it. The two places that deserve a reader first are Lemma 2
  (finite steps from infinitesimal ones, with overlapping patches) and the use of Grimmett-Manolescu, Theorem 3.2, for weights that are only bounded by the canonical ones.
- The cited theorems were not re-proved. Kesten 1980, the sharpness theorem and Strassen's theorem were quoted from memory; Grimmett-Manolescu was read in the arXiv version.
