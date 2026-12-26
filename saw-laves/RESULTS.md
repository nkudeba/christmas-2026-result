# Self-avoiding walks on the eight Laves lattices: certified bounds on the connective constant

The connective constant mu of a lattice is the growth rate of the number c_n of n-step self-avoiding walks. This folder gives certified upper bounds for mu
on all eight Laves lattices (the duals of the Archimedean tilings that are not themselves Archimedean), every one below the published upper bound we found,
and five certified lower bounds above the published lower bound.

**Published values.** The published bounds are those of S. E. Alm, *Upper and lower bounds for the connective constants of self-avoiding walks on the
Archimedean and Laves lattices*, J. Phys. A 38 (2005) 2055-2080. We read them in Table 4.1 of R. Parviainen's thesis (Uppsala University 2004,
uu.diva-portal.org, diva2:164546), not in Alm's paper. The text columns of that table are shifted against each other; the rows were identified by their order
and by the square-lattice row (2.62006, 2.67920). **Someone should compare these numbers with Alm's paper before relying on the comparison.**
A search found no bound for a Laves lattice newer than 2005. A failed search does not show that nothing better exists.

## Certified upper bounds

| Lattice | Published bounds | Estimate | **Certified upper bound** | Exact fraction | K, H, A | States | Share of the gap to the estimate closed |
|---|---|---|---|---|---|---|---|
| D(3^2,4,3,4) Cairo | 2.09257 to 2.16832 | 2.132 | **2.1535751** | 21535751/10000000 | 30, 9, 4 | 6,286,145 | 41% |
| D(3^3,4^2) prismatic pentagonal | 2.11289 to 2.18672 | 2.152 | **2.1752522** | 10876261/5000000 | 28, 9, 4 | 5,396,360 | 33% |
| D(3^4,6) floret | 2.15481 to 2.23507 | 2.193 | **2.2180058** | 11090029/5000000 | 26, 9, 4 | 3,130,238 | 41% |
| D(3,4,6,4) deltoidal trihexagonal | 2.69342 to 2.82818 | 2.763 | **2.7980406** | 13990203/5000000 | 22, 6, 4 | 8,703,242 | 46% |
| D(3,6,3,6) dice | 2.70423 to 2.81774 | 2.761 | **2.7993425** | 1119737/400000 | 22, 6, 4 | 5,271,986 | 32% |
| D(4,8^2) tetrakis square | 4.30471 to 4.56537 | 4.442 | **4.5184299** | 45184299/10000000 | 17, 4, 4 | 5,225,281 | 38% |
| D(4,6,12) kisrhombille | 4.46305 to 4.78723 | 4.624 | **4.7146779** | 47146779/10000000 | 15, 4, 4 | 2,912,719 | 44% |
| D(3,12^2) triakis triangular | 5.37715 to 5.79621 | 5.595 | **5.7017833** | 57017833/10000000 | 14, 4, 4 | 762,388 | 47% |

The estimates are the ones quoted with the old bounds; nothing here depends on them. These bounds use the theorem of Grimmett, Holroyd and Peres on
extendable walks (statement (E) below).

### "Plain" upper bounds (no cited theorem)

These use only vertices that the walk has visited, so they do not need statement (E). Each is still below the published bound.

| Lattice | Published | Plain upper bound | Exact fraction | K, H, A | States |
|---|---|---|---|---|---|
| D(3^2,4,3,4) Cairo | 2.16832 | 2.1609107 | 21609107/10000000 | 24, 10, 4 | 2,350,303 |
| D(3^3,4^2) prismatic pentagonal | 2.18672 | 2.1804754 | 10902377/5000000 | 24, 10, 4 | 2,786,363 |
| D(3^4,6) floret | 2.23507 | 2.2260336 | 1391271/625000 | 22, 9, 4 | 2,299,780 |
| D(3,4,6,4) deltoidal trihexagonal | 2.82818 | 2.8083428 | 7020857/2500000 | 18, 6, 4 | 858,489 |
| D(3,6,3,6) dice | 2.81774 | 2.8051302 | 14025651/5000000 | 20, 6, 4 | 2,237,402 |
| D(4,8^2) tetrakis square | 4.56537 | 4.5279310 | 4527931/1000000 | 15, 4, 4 | 912,572 |
| D(4,6,12) kisrhombille | 4.78723 | 4.7375804 | 11843951/2500000 | 12, 4, 4 | 195,098 |
| D(3,12^2) triakis triangular | 5.79621 | 5.7033970 | 5703397/1000000 | 14, 4, 4 | 894,987 |

## Certified lower bounds from bridges

Two separate counting programs, then an exact inequality (proof below). These do not use statement (E).

| Lattice | Published lower bound | **Certified lower bound** | Exact fraction | Longest bridge N | Better than the published one? |
|---|---|---|---|---|---|
| D(3^2,4,3,4) Cairo | 2.09257 | **2.0936333** | 20936333/10000000 | 35 | yes |
| D(3^3,4^2) prismatic pentagonal | 2.11289 | **2.1137769** | 21137769/10000000 | 34 | yes |
| D(3^4,6) floret | 2.15481 | not computed |  |  | no, the published bound stands |
| D(3,4,6,4) deltoidal trihexagonal | 2.69342 | **2.6947504** | 1684219/625000 | 25 | yes |
| D(3,6,3,6) dice | 2.70423 | not computed |  |  | no, the published bound stands |
| D(4,8^2) tetrakis square | 4.30471 | not computed |  |  | no, the published bound stands |
| D(4,6,12) kisrhombille | 4.46305 | **4.4717456** | 2794841/625000 | 18 | yes |
| D(3,12^2) triakis triangular | 5.37715 | **5.3839201** | 53839201/10000000 | 16 | yes |

## Which files are here

The certificates behind the two upper-bound tables have 12 bytes per state, about 452 MB for the first table and 150 MB for the plain table, so **they are not
in this package**. They can be made again with `run_list.sh lists/table.txt` (see below), and the complete output of each original run and of its check by
`check_cw` is in `logs/NAME.log`. A new run can give a bound that differs in the last digit or so (about 1e-6), because the values come from a floating-point
iteration; the checkers do not depend on this.

What is here (`certs/`, 13 MB) are 19 smaller certificates. Each of the 16 Laves ones already beats the published upper bound; square and honeycomb are validation runs.

| Certificate | Published | Certified by both checkers |
|---|---|---|
| D33434-K18-H8-A4 (Cairo) | 2.16832 | mu <= 21661161/10000000 = 2.1661161 |
| D33434-K20-H8-A4-plain | 2.16832 | mu <= 21668649/10000000 = 2.1668649 |
| D33434-milestone (first certificate, same parameters as K18) | 2.16832 | mu <= 21661127/10000000 = 2.1661127 |
| D33344-K20-H8-A4 (prismatic pentagonal) | 2.18672 | mu <= 21833851/10000000 = 2.1833851 |
| D33344-K20-H8-A4-plain | 2.18672 | mu <= 21864649/10000000 = 2.1864649 |
| D33336-K16-H8-A4 (floret) | 2.23507 | mu <= 5579119/2500000 = 2.2316476 |
| D33336-K18-H8-A4-plain | 2.23507 | mu <= 22335963/10000000 = 2.2335963 |
| D3464-K14-H6-A4 (deltoidal trihexagonal) | 2.82818 | mu <= 2817787/1000000 = 2.8177870 |
| D3464-K14-H6-A4-plain | 2.82818 | mu <= 28214213/10000000 = 2.8214213 |
| Dkagome-K16-H5-A4 (dice) | 2.81774 | mu <= 28120567/10000000 = 2.8120567 |
| Dkagome-K16-H5-A4-plain | 2.81774 | mu <= 14079021/5000000 = 2.8158042 |
| D488-K11-H3-A4 (tetrakis square) | 4.56537 | mu <= 45593877/10000000 = 4.5593877 |
| D488-K11-H3-A4-plain | 4.56537 | mu <= 22802043/5000000 = 4.5604086 |
| D4612-K9-H3-A4 (kisrhombille) | 4.78723 | mu <= 23864231/5000000 = 4.7728462 |
| D4612-K9-H3-A4-plain | 4.78723 | mu <= 47755659/10000000 = 4.7755659 |
| D31212-K10-H3-A4 (triakis triangular) | 5.79621 | mu <= 57432591/10000000 = 5.7432591 |
| D31212-K10-H3-A4-plain | 5.79621 | mu <= 57443779/10000000 = 5.7443779 |
| square-K14-H6-A4 | 2.67920 | mu <= 5384067/2000000 = 2.6920335 |
| honeycomb-K24-H8-A4 | 1.84776 (exact) | mu <= 3742443/2000000 = 1.8712215 |

The bridge counts behind all five lower bounds are in `lower/` (`NAME-N<N>.fwd` from `bridges.c`, `NAME-N<N>.rev` from `bridges_rev.cpp`, heights in `NAME.heights`),
so the lower bounds can be checked in seconds.

Lattice names in file names: D33434 = D(3^2,4,3,4), D33344 = D(3^3,4^2), D33336 = D(3^4,6), D3464 = D(3,4,6,4), Dkagome = D(3,6,3,6), D488 = D(4,8^2),
D4612 = D(4,6,12), D31212 = D(3,12^2).

Programs: `gen_lattices.py` (lattice tables, duals of the Archimedean tilings), `laves_saw.c` (finds the vector), `check_cw.cpp` and `check_small.py` (checkers; no code
shared with `laves_saw.c` or with each other), `brute.c` (walk counts), `bridges.c` and `bridges_rev.cpp` (bridge counts, no shared code), `lower_bound.py`
(exact inequality for the lower bounds), `run_list.sh`, `run_lower.sh`, `recheck_small.py`, `run_checks.sh`. `independent/` holds a second, independently written
checker (`chk.cpp`, with `lat.py`, which builds the lattices from their vertex types in exact arithmetic) and a second bridge counter (`irb.cpp`, `irbchk.py`).

## How to check

```
bash run_checks.sh 4          # Linux or WSL, gcc/g++/python3; about 15 seconds: both C++ checkers on certs/, a damaged copy, the five lower bounds
python3 recheck_small.py 4    # the slow exact Python checker on all of certs/ (tens of minutes)
python3 check_small.py certs/D33434-milestone.cert lattices/D33434.txt D33434     # one certificate; expect ACCEPTED: mu <= 21661127/10000000 = 2.1661127
```

`check_small.py` makes its checks with `assert`, so it must not be run with `python -O`. A certificate with the suffix `-plain` must be checked with the extra
argument `plain` (both checkers; `run_checks.sh` and `recheck_small.py` do this).

Making the large certificates again (Linux, 4 GB memory, hours of computing):

```
gcc -O3 -march=native -o laves_saw laves_saw.c -lm -lpthread
g++ -O2 -march=native -std=c++17 -o check_cw check_cw.cpp -lpthread
bash run_list.sh lists/table.txt 3 big     # makes and checks each run of the tables; resumes from checkpoints
./check_cw lattices/D33434.txt 33434 big/D33434-K30-H9-A4.cert 3            # checks one again (add "plain" for -plain files)
```

Recounting the bridges (minutes to hours):

```
gcc -O3 -march=native -o bridges bridges.c -lpthread
g++ -O3 -march=native -std=c++17 -o bridges_rev bridges_rev.cpp -lpthread
./bridges lattices/D3464.txt lower/D3464.heights 25 3 a; ./bridges_rev lattices/D3464.txt lower/D3464.heights 25 3 b
python3 lower_bound.py bound 25 a b
```

**Certificate format.** One text line, `TABLE lambda P / Q states N ...`, ended by a newline. Then N records of 12 bytes, little-endian: the walk code (unsigned 64-bit) and
the value X (32-bit float), in increasing order of the code. Number all walks without immediate reversal by length, then by start class, then by their steps in lexicographic
order (step i = i-th neighbour in the table; the reversing step is left out); the numbering starts at 0 with the walks of no steps. Start classes are only the least class
of each orbit under the symmetries. The code of a walk is the least number among its images under the symmetries that send its start class to that least class.
**Table format** (`lattices/`): the number of classes, then for each class its degree and, in cyclic order, the class and the cell shift (x, y) of each neighbour.

K is the largest size of a stored walk: its number of steps plus A/4 times the graph distance of its ends, rounded up. H is the age, in steps, from which a possible short
cut must be made. A checker does not need K or H.

## The exact statement each check establishes

Notation. G is the lattice, S = (s_0, ..., s_m) a self-avoiding walk, X(S) > 0 the stored value, P/Q the stored fraction.
The certificate stores N walks, one for each orbit under the translations and symmetries of G; A is the set of all their images, and X is constant on orbits.
For a walk S in A and a neighbour v of s_m, the rules proved below either refuse the step (allowed only if no doubly extendable walk can make it) or give a
walk T(S,v) in A, obtained from S.v by dropping old vertices and by short cuts.

**`check_cw` prints ACCEPTED only if all of these hold:**

1. The table describes a connected, periodic, planar map (Euler number 0 on the quotient, every face closes up) in which every face has the degree sequence
   of the name in cyclic order, up to reflection (for example 3,3,4,3,4 for the dual of the Archimedean tiling (3^2,4,3,4)).
2. For each of the N stored walks S: Q * sum over v of X(T(S,v)) <= P * X(S), where v runs over the steps that are not refused. The stored 32-bit floats are read as
   exact integers after scaling, and the sums are done in 128-bit integers. T(S,v) is recomputed by the checker and must be stored; otherwise it rejects.
   (Where the proof says "the image with the least X", both checkers take W if it is stored, otherwise the longest stored suffix of each candidate, and then the
   least X among those. Every candidate is sound, so this can only make the sum larger.)
3. Every walk with the least stored number of steps, from a vertex of each class, that is not refused lies in A. So every long walk has a starting state.

**`check_small.py` prints ACCEPTED only if** 2 and 3 hold, computed again with exact fractions, other data structures and its own geometry, and instead of 1 the table
is isomorphic to an explicit description of the lattice written separately in that program.

**What follows, with the proof below.** Let e_n(v) be the number of n-step walks from v that extend to infinity at both ends. From 2 and 3, by induction on n,
e_n(v) <= C (P/Q)^n with a constant C that does not depend on n or v. By the theorem of Grimmett, Holroyd and Peres (statement (E)), e_n has the same growth rate mu
as c_n. Hence **mu <= P/Q**. For a certificate checked with `plain`, nothing is refused and no blocked vertex is used, so the same
induction gives c_n(v) <= C (P/Q)^n for all walks, and mu <= P/Q follows without (E).

None of the checks gives a lower bound, says how far P/Q is from mu, checks the written proof, or shows that the bound was not known before.

## Why the computation gives an upper bound

G is one of the lattices: an infinite, connected, planar periodic graph. Z^2 acts on it by translations with finitely many vertex
classes, so G is quasi-transitive but not vertex-transitive. c_n(v) is the number of n-step self-avoiding walks (SAWs) from v, and
c_n = max_v c_n(v), a maximum over finitely many classes.

**The connective constant.** Cutting an (m+n)-step SAW after m steps gives c_{m+n} <= c_m c_n, so mu = lim c_n^{1/n} exists (Fekete).
Every bound below holds for the maximum over all start classes, so also for each start vertex. That c_n(v)^{1/n} tends to the same mu
for every v is Hammersley's theorem for connected quasi-transitive graphs (1957). It is not needed for an upper bound.

**Extendable walks.** A SAW is doubly extendable if it is a piece of a two-way infinite SAW. Let e_n(v) count the doubly extendable
n-step SAWs from v. Grimmett, Holroyd and Peres (*Extendable self-avoiding walks*, arXiv:1307.7132v2, Theorem 1(i); we read the statement and definitions,
not the proof) prove that lim (max_v e_n(v))^{1/n} exists and equals mu, for every infinite, locally finite, strongly connected, quasi-transitive directed graph.
An undirected graph is the case where every edge is directed both ways, so the theorem covers all lattices here. Hence:

> (E) If e_n(v) <= C L^n for all v and n, then mu <= L.

The bounds marked "plain" do not use (E). They bound c_n(v) itself.

**Valid states.** Let w = (w_t), t in Z, be a two-way infinite SAW. A SAW S = (s_0..s_m) in G is *valid at time t* if
(a) s_m = w_t; (b) no w_u with u > t lies on S; (c) there is an infinite SAW P that starts at s_0, meets S only in s_0, and contains no
w_u with u > t. At t = 0 the one-vertex walk (w_0) is valid: take P = w_0, w_-1, w_-2, ...

1. *Step.* If S is valid at t, then v = w_{t+1} is a neighbour of s_m, is not on S by (b), and W = (s_0..s_m, v) is valid at t+1 with
   the same P: P does not contain v by (c).
2. *Refusal.* If W = (s_0..s_m) is valid, then s_m and s_0 each have an infinite path that avoids the rest of W: the future
   w_t, w_{t+1}, ... by (b), and P by (c). So if a finite search shows that one of them has none, W is not valid, and the step to v is not
   made by any two-way infinite SAW.
3. *Forgetting old vertices.* If S is valid, so is each suffix (s_a..s_m): use the path s_a, s_{a-1}, ..., s_0 followed by P. It is
   self-avoiding, meets the suffix only in s_a, and avoids the future by (b) and (c).
4. *Blocked vertices.* Let W be valid at t. Let u be a vertex off W with at most one neighbour off W, and adjacent neither to s_m nor
   to s_0. Then u is not in the future and not on P. If u = w_r with r > t, then r >= t+2, because u is not adjacent to w_t. So w_{r-1}
   and w_{r+1} are two different neighbours of u in the future, hence off W, a contradiction. If u is on P, it is not its first vertex
   (s_0 is on W) nor its second (u is not adjacent to s_0), so its two neighbours on P are off W, the same contradiction.
5. *Short cuts.* Let W be valid and let S' be any SAW from s_0 to s_m whose vertices are vertices of W or vertices blocked by W in the
   sense of 4. Then S' is valid with the same P. The programs use S' made from W by one or two replacements of a piece
   s_i..s_j by the edge s_i s_j, or by s_i, u, s_j with u blocked. By 3, every suffix of S' is valid too.

**The automaton.** A finite set A of SAWs is stored, closed under translations and the symmetries of G (the file has one walk per orbit),
with numbers X(S) > 0 that are constant on orbits. For S in A and a neighbour v of its last vertex, off S, let W = S.v. If W is refused by
rule 2, there is no transition. Otherwise T(S,v) is an element of A that is W itself or a suffix of a walk S' of rule 5.
The checker verifies for every S in A

> (I)  sum over v of X(T(S,v)) <= L X(S),

and that every SAW with m_0 steps that is not refused at any step belongs to A, where m_0 is the least number of steps of a walk in A.
Rules 2, 4 and 5 and the set A are invariant under the symmetries of G, so (I) for one walk of an orbit gives (I) for all of it.

**Conclusion.** Take a doubly extendable n-step SAW from v, n >= m_0, and a two-way infinite SAW w that extends it. Let S(m_0) be its first m_0 steps
and S(t+1) = T(S(t), w_{t+1}). By 1 to 5 every transition exists and every S(t) is valid. T does not depend on w, so different n-step
walks give different sequences of steps in the automaton. So e_n(v) is at most the number of (n-m_0)-step paths in the automaton that start
at the m_0-step walks from v. With M the transition matrix, (I) says M X <= L X entrywise, and M has non-negative entries, so
M^k X <= L^k X (the Collatz-Wielandt bound). The number of k-step paths from S is at most (M^k X)(S) / min X <= L^k X(S) / min X. Therefore
e_n(v) <= C L^n with C independent of n and v, and mu <= L by (E). QED

**Plain bounds.** If no step is refused and only short cuts along edges are used, then all vertices of all states were visited by the walk. Then
(a) and (b) alone carry the argument for every finite SAW, extendable or not, and c_n(v) <= C L^n directly.

**Non-transitive graphs.** The start class is part of the state (a state is a walk with its vertex classes), one vector X covers all classes at once, and the
constant C is a maximum over the classes. M need not be irreducible for this argument.

## Why the bridge counts give a lower bound

This is Kesten's method for a graph with several vertex classes. It does not use statement (E).

Let h be a height on the vertices with h(v + t) = h(v) + l(t) for every translation t, l linear. (The files `lower/NAME.heights` hold integers A, B, H[0], H[1], ...
with h(class c, cell (x, y)) = A x + B y + H[c]. Any choice is allowed. The one used puts each vertex at the mean height of its neighbours.)
A **bridge** is a self-avoiding walk (s_0..s_n), n >= 1, with h(s_0) < h(s_i) <= h(s_n) for 0 < i <= n. An index 0 < j < n is a **cut** if h(s_i) <= h(s_j) for i <= j and
h(s_i) > h(s_j) for i > j. A bridge without a cut is **irreducible**. F_n(c, d) is the number of irreducible bridges with n steps from a fixed vertex of class c to
any vertex of class d, and F_N(x) is the matrix with entries sum_{n <= N} F_n(c, d) x^n.

1. *Joining.* If one bridge ends where a second one starts, the vertices of the second, after its start, lie strictly above all of the first. So the joined walk is
   self-avoiding, and it is a bridge.
2. *Uniqueness.* Join irreducible bridges. Each joint is a cut. A cut inside one of the pieces would be a cut of that piece, which has none. So the cuts are exactly the
   joints, and different chains of irreducible bridges give different bridges.
3. *Growth.* So the number of self-avoiding walks from class c with n steps is at least the coefficient of x^n in the sum over k of (F_N(x)^k 1)(c).
   Suppose F_N(x) y >= y entrywise for some x > 0 and some vector y >= 0, y != 0. All entries of F_N(x) are non-negative, so F_N(x)^k y >= y for every k.
   Take c with y_c > 0. Then sum_k (F_N(x)^k 1)(c) >= sum_k y_c / max(y) is infinite. So sum_n c_n(c) x^n diverges, limsup c_n(c)^{1/n} >= 1/x, and **mu >= 1/x**. QED

**What the programs establish.** `bridges.c` (forward search) and `bridges_rev.cpp` (search from the last vertex downwards; no shared code) each count F_n(c, d) for n <= N.
`lower_bound.py bound N FILE1 FILE2` stops unless both files are equal, and then verifies F_N(x) y >= y in integers, with x = 10^7/P. It prints mu >= P/10^7.
That the table is the named lattice is checked by the two checkers of the upper bounds.

**Tests.** For all eight lattices the counts of all bridges agree between both programs, and the irreducible counts agree with F = 1 - 1/B computed from them (n up to 9 to 22).
Direct listing in Python (`lower_bound.py brute`) agrees for Cairo and the square lattice (n <= 7), the honeycomb (n <= 11), and for the count files of D(3,4,6,4) and
D(3^3,4^2) (n <= 8). A count file with one count raised by 1 is refused. Honeycomb, N = 26: mu >= 1.8054887, below the exact 1.8477591, as it must be. Square, N = 18:
mu >= 2.5538997, below the published lower bound 2.62006.

## Validation

| Test | Result |
|---|---|
| Plain memory K on the square lattice (short cuts and refusal off) | K = 4, 6, 16, 22: 2.8312, 2.7756, 2.6939, 2.6791987. The published values are 2.8312 (K = 4) and 2.679192495 (K = 22, Pönitz and Tittmann, as quoted in arXiv:2211.16146). Ours is larger by the safety margin of 6e-6 |
| Honeycomb, exact value sqrt(2+sqrt(2)) = 1.8477591 | Upper bounds 1.8748 (K = 20), 1.8712215 (K = 24): above it, as they must be. Lower side from bridges: 1.8054887 |
| Walk counts, `brute.c` | Kisrhombille, degree 12, 6 and 4 classes: equal to OEIS A326743, A326744, A326745 for n = 1 to 9 |
| Lattice tables | `check_small.py` builds all eight lattices from a different description and finds an isomorphism with each table. `check_cw.cpp` checks that every face closes up and has the degree sequence of its name. `independent/lat.py` grows each Archimedean tiling in exact arithmetic, takes the dual, and finds an isomorphism with each table |
| Every extendable walk is accepted | Cairo, K = 10: all 333,248 walks of 13 steps followed. 322,448 are doubly extendable, none was refused (`check_small.py --accept`) |
| Damaged certificate | One value lowered by 0.1%: rejected, 1 state violates the inequality |

## What is not proved

- The published values were read in a thesis table, not in Alm's paper.
- The bounds of the first table rest on a theorem of Grimmett, Holroyd and Peres that is cited, not reproved; its statement and definitions were read, not its proof. The plain bounds do not use it.
- The lower bounds rest on two enumeration programs that agree, and on the exact inequality. Neither program was verified formally.
- `check_cw` and the independent checker were not verified formally. The largest certificates (those of the two upper-bound tables) were checked by the two C++ checkers, not by the Python checker.
- `check_cw` ignores up to 11 stray bytes at the end of a certificate. `check_small.py` makes its checks with `assert`, so it must not be run with `python -O`.
- That each table is the named Laves lattice rests on the degree sequence round every face (C++) and on isomorphisms with two separate constructions (Python).
- Priority is not established. Searches of Zenodo, arXiv, OEIS and GitHub found no bound for a Laves lattice newer than 2005. A failed search is not an absence.
  Related work: J. Hernandez, Zenodo record 24986341 (December 2026), certified two-sided bounds for Z^d, the triangular and several Archimedean lattices, and Zenodo
  record 24625408 (November 2026), lower bounds for eight Archimedean lattices; by their record pages neither treats a Laves lattice. The Laves lattices are the duals
  of the Archimedean ones, so the step from there to here is small. For the square lattice, better upper bounds than Pönitz and Tittmann's are known (Couronné,
  arXiv:2211.16146), and Q. He (arXiv:2508.01993) has software for Alm's method applied to the square, cubic, triangular and hexagonal lattices.
- The method is not new: walks with finite memory (Pönitz and Tittmann), short cuts and refusal of trapped walks (Couronné, square lattice, arXiv:2211.16146),
  and bridges (Kesten). The rules used here are stated and proved above.
