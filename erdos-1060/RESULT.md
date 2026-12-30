# Erdős problem #1060: exact counts for a family of large fibres, and a barrier for polynomial constructions

## The problem

Let f(n) be the number of positive integers k with k·σ(k) = n, where σ(k) is the sum of the divisors of k. Erdős problem
#1060 (https://www.erdosproblems.com/1060; Guy, *Unsolved Problems in Number Theory*, B11) asks whether
f(n) ≤ n^{o(1/log log n)}, and perhaps even f(n) ≤ (log n)^{O(1)}. OEIS A327153 lists f, and A212490 lists the least n with
f(n) equal to a given value. **The problem stays open, and nothing here settles it.** Write h(k) = k·σ(k).

Status of the problem when this was written (December 2026, as reported in the sources named; not re-checked by us):
- Several upper bounds of the shape f(n) ≤ exp((c + o(1)) log n / log log n) have been posted, in the forum thread and in
  repositories.
- Brian Yu (25 December 2026; github.com/spiderduckpig/erdos-1060-conditional, Lean in spiderduckpig/erdos-1060-lean, Hexagon
  preprint 2612.08060) disproved the bound conditionally. He assumes the Bateman–Horn conjecture for one admissible tuple of 60
  integer polynomials; as we read his paper, they have degrees 2, 4 and 8.
- With the 52 Mersenne primes known (mersenne.org, 30 December 2026), S. D. Kominers ("On the number of solutions of
  kσ(k) = n", scottkom.com, July 2026, Remark 4.2, which credits Mąkowski) gives an n with f(n) ≥ 52. Infinitely many
  Mersenne primes would make f unbounded.

This folder has two parts.
- **Part A** counts exactly the solutions for a family of large fibres. Two members are larger than any published fibres we found:
  f = 11 at about 5.02·10^41, and f = 101.
- **Part B** proves a barrier for constructions from prime values of polynomials. We expect Yu's construction to be of this kind,
  but we have not checked it against his paper. The barrier explains why such a construction needs prime values of nonlinear
  polynomials, and what shape those polynomials must have.

## Part A: explicit large fibres

For a finite set M of odd primes p ≥ 5 such that every M_p = 2^p − 1 (p in M) is prime, put P = Σ_{p∈M} p and

  n_M = 2^{P−1} · 196560 · ∏_{p∈M} M_p = 2^{P+3} · 3^3 · 5 · 7 · 13 · ∏_{p∈M} M_p.

Here 196560 = 315·σ(315) = 351·σ(351), the smallest collision of h with both arguments odd (OEIS A337875).

The construction is not ours. D. Suteu's 2020 bound for f = 9 in A212490 is exactly n_M for M = {5, 7, 13, 17}, so the family
appears to be his, or at least contains his example. What follows is the exact count for every member, and two members.

**Theorem A.** f(n_M) = 2|M| + 1 exactly.

*The solutions.* Write r = |M|.
- For each p₀ in M there are two solutions, k = 2^{p₀−1} · 3²·5·7 · ∏_{p∈M, p≠p₀} M_p and k = 2^{p₀−1} · 3³·13 · ∏_{p∈M, p≠p₀} M_p.
  This uses σ(2^{p₀−1}) = M_{p₀}, σ(M_p) = 2^p, and the gadget 315 ↔ 351.
- There is one more: k = 2²·3²·5 · ∏_{p∈M} M_p. Here σ(2²) = 7 supplies the factor 7 that 315 = 3²·5·7 would otherwise
  bring.

These 2r + 1 numbers are distinct, and each has h(k) = n_M; `check_records.py` recomputes this from the factorisations.

*Why there are no others.* Every solution k divides n_M, so k = 2^a·3^b·5^c·7^d·13^e·∏_{p∈S} M_p with S ⊆ M. Also σ(2^a) =
2^{a+1} − 1 must divide n_M.
- By Bang's theorem (A. S. Bang, 1886; the case a = 2, b = 1 of Zsigmondy's theorem), for every m ≥ 2 other than m = 6, the
  number 2^m − 1 has a prime factor q whose multiplicative order of 2 is exactly m.
- The odd primes of n_M are 3, 5, 7 and 13, where 2 has order 2, 4, 3 and 12, and the M_p, where 2 has order p.
- So a + 1 lies in {1, 2, 3, 4, 6, 12} or in M.
- **S is forced.** Each M_p (p ∈ M) is at least 31. It divides none of σ(3^b), σ(5^c), σ(7^d) and σ(13^e), which are products of
  1, 4, 13, 40, 6, 8 and 14. It divides none of the σ(M_q) = 2^q. And M_p | 2^{a+1} − 1 exactly when p | a + 1, which for the
  allowed values of a + 1 means a + 1 = p.
  - So the exponent of M_p in h(k) is [p ∈ S] + [a + 1 = p], and it must be 1.
  - Hence S = M ∖ {a + 1} if a + 1 ∈ M, and S = M otherwise.
- **Case a + 1 = p₀ ∈ M.** Then k = 2^{p₀−1}·m·∏_{p≠p₀} M_p with m odd, and h(k) = 2^{P−1}·∏M·h(m). So h(m) = 196560. Since
  h(m) > m², m < 444, and a search of the odd m below 444 finds exactly m = 315 and m = 351.
- **Case a + 1 ∈ {1, 2, 3, 4, 6, 12}.** Then S = M, k = k′·∏M with k′ = 2^a·m, and h(k) = 2^P·∏M·h(k′). So h(k′) = 98280, and
  a search of k′ < 314 finds only k′ = 180 = 2²·3²·5.
- That gives exactly the 2r + 1 solutions above. `check_records.py` runs both searches. It also runs the same case analysis
  symbolically over all (a, b, c, d, e), for any M.

*Checks* (`check_records.py`; its output is in `CHECKS.md`):
- **The case analysis**, run for all 50 known Mersenne exponents ≥ 5, gives 101 solutions.
- **A theory-free fibre solver.** A depth-first search over the divisors of n, with σ(q^e) factored exactly, uses neither Bang's
  theorem nor any other theory. It agrees with the case analysis on all 64 subsets M of {5, 7, 13, 17, 19, 31} and on 6
  larger sets.

**Corollary A1 (f = 11).** With M = {5, 7, 13, 17, 19}:

  n = 2^64 · 3^3 · 5 · 7 · 13 · 31 · 127 · 8191 · 131071 · 524287 = 502195626431459092275897275742487094231040 ≈ 5.02·10^41,

and f(n) = 11 exactly. So the least n with f(n) = 11 is at most 5.03·10^41.
- A212490 lists no term or bound for f = 10 or f = 11.
- The only published n with f(n) = 11 that we found is 2^10 times the product of the first 11 even perfect numbers, about
  4.25·10^212. These are the products in D. Suteu's conjecture in A212490. The exact count of solutions for such products is
  proved in Lean in github.com/lefttosolve2/open-math-agents (`solCount_prod_even_perfect`).
- The same family with M = {5, 7, 13, 17} gives f = 9 at 1826980530660612389572800675840, which is Suteu's published bound for 9
  in A212490 (2020). That member is not new.

**Corollary A2 (f = 101).** With M the 50 Mersenne exponents p ≥ 5 among the 52 known, n_M is an explicit integer of
1,433,009,293 bits with f(n_M) = 101. The previous largest explicit fibre we found was Kominers's f ≥ 52.
- Each further Mersenne prime adds 2 to the count.
- The primality of M_p for p > 607 is taken from GIMPS (the Great Internet Mersenne Prime Search) and not re-checked here.
  `check_records.py` re-proves it for p ≤ 607, by trial division for p < 40 and by the Lucas–Lehmer test above.

These are finite results. They say nothing about the growth of f, since it is not known that there are infinitely many Mersenne
primes.

## Part B: a barrier for polynomial constructions

### Setting

A **polynomial collision family** consists of the following:
- distinct non-constant polynomials g_1, …, g_s ∈ Z[t] in t = (t_1, …, t_r), called **nodes**, each irreducible and primitive;
- exponents a_i, b_i ≥ 0, and positive integers A, B;
- an identity in Q[t]:

  (I)  h(A) · ∏_i g_i^{a_i} σ_{a_i}(g_i) = h(B) · ∏_i g_i^{b_i} σ_{b_i}(g_i),  where σ_e(X) = 1 + X + … + X^e;

- one **witness point** t* ∈ Z^r at which the values g_i(t*) are distinct odd primes.

The identity (I) is h(A·∏g_i^{a_i}) = h(B·∏g_i^{b_i}) read at points where the g_i are distinct primes prime to AB. If such a
collision holds at a Zariski-dense set of prime points, then (I) holds, since σ(p^e) = σ_e(p). Part B assumes (I). Collisions
confined to a proper subvariety, with no identity in the variables used, are not covered.
- A node is **differing** if a_i ≠ b_i, and we assume at least one is.
- The family is **odd** if A and B are odd squares and every a_i, b_i is even. This is the case n odd, since every k with h(k)
  odd is an odd square.

A construction that takes collisions at simultaneous prime values of integer polynomials, along a Zariski-dense set, is a family
of this kind. We expect Yu's construction to be one, but we have not checked it in detail. Write Φ_d for the d-th cyclotomic
polynomial, so that σ_e(X) = ∏_{d | e+1, d > 1} Φ_d(X).

**Lemma 0 (parents).** Every differing node g_i has a **parent**: a differing node g_j, j ≠ i, and some d ≥ 2 with
[d | a_j + 1] ≠ [d | b_j + 1] and g_i | Φ_d(g_j) in Q[t]. Write this as an edge j → i labelled d.
- In an odd family every label d is odd, hence d ≥ 3.
- In any family the **top node**, the differing node with the largest value at t*, has a parent edge with label d ≥ 3.

*Proof.*
- Take g_i-adic valuations of (I) in the factorial ring Q[t]. g_i does not divide g_j for j ≠ i: they are distinct primitive
  irreducibles, and they are not associate, since their values at t* are distinct positive primes. It does not divide
  Φ_d(g_i), since Φ_d(0) = 1. Non-differing nodes contribute equally to both sides. So the exponent a_i − b_i ≠ 0 must be
  balanced by some Φ_d(g_j) that occurs to different powers on the two sides.
- In an odd family, e + 1 is odd, so d is odd.
- For the top node g_i, suppose its parent edge had d = 2. Then g_i | g_j + 1, and by Gauss's lemma the prime g_i(t*) divides the
  even number g_j(t*) + 1. These two odd primes differ, so g_j(t*) + 1 ≥ 2g_i(t*). That gives g_j(t*) > g_i(t*), contradicting
  the choice of the top node. ∎

For integers, Lemma 0's top-node statement is the known "largest differing prime" lemma (Jandhyala, Lean theorem `lemmaT` in
github.com/jvvk/mathematics, Zenodo 10.5281/zenodo.25631427; cubres/erdos-1060-research, Theorem 10; Kominers). It is recalled
here because everything below rests on it.

### Theorem B1 (no differing node has a real zero)

In every polynomial collision family, every differing node is strictly positive on all of R^r. Hence:
- every differing node has even degree ≥ 2;
- every node with a real zero (every affine-linear form, for example) is non-differing, and cancels from (I);
- the family has at least two differing nodes.

So no such family can draw its differing primes from linear forms, whether through Dirichlet's theorem, Green–Tao–Ziegler or
Maynard–Tao. Linear nodes may occur, but they cancel. Any construction of this kind needs simultaneous prime values of at least
two polynomials of even degree that are strictly positive on R^r. The degrees we read in Yu's paper, 2, 4 and 8, agree with
this.

*Proof.*
- **Label d ≥ 3.** If j → i has label d ≥ 3 and g_i(z) = 0 at a real point z, then Φ_d(g_j(z)) = 0 with g_j(z) real. That is
  impossible, since Φ_d has no real root for d ≥ 3.
- **Label 2.** If j → i has label 2 and g_j has no real zero, then g_j > 0 on the connected set R^r, because g_j(t*) > 0. So
  g_i divides g_j + 1 > 0 in Q[t], and g_i has no real zero.
- **Label-2 edges.** These strictly decrease the value at t*, as in the proof of Lemma 0, so they form no cycle.
- **Combining.** Let I be the set of differing nodes with a real zero. Every edge into I has label 2 and starts in I, and every
  node of I has a parent. Following parents inside the finite set I would therefore give a cycle of label-2 edges. So I is empty.
- **Consequences.** A polynomial with no real zero has constant sign on R^r, and the sign here is positive. Restricting to a
  line through t* in a direction where the top-degree part does not vanish gives a one-variable polynomial with no real root,
  so the degree is even. A single differing node would have no parent. ∎

### Theorem B2 (shape of the top node; the algebra is Capelli's)

Let P ∈ Q[t] be irreducible, g ∈ Q[t], d ≥ 3, and P | Φ_d(g). By Lemma 0 this is the situation of the top node, and of every
differing node of an odd family. Then:
- **(a) Geometric reducibility.** Over Q̄, P = c·π_1⋯π_m with distinct absolutely irreducible π_k, permuted transitively by
  Gal(Q̄/Q). Each π_k divides g − ζ_k for exactly one primitive d-th root of unity ζ_k, and k ↦ ζ_k is Galois-equivariant and
  onto. So φ(d) divides m, and m ≥ 2. P is never absolutely irreducible, and its degree is even.
- **(b) Disjointness.** Components with ζ_k ≠ ζ_l have no common complex zero.
- **(c) A local test.** If P has a zero in L^r, for a field L of characteristic 0, then L contains a primitive d-th root of unity.
  So P has no real zero, no zero in any number field without ζ_d, and no zero over Q_p when p ≢ 1 (mod d). For such p, a primitive
  integer multiple of P has no nonsingular zero mod p, and the p-adic valuation of P(t) is bounded on Z^r.
- **(d) One variable when the components are linear.** If every π_k is linear, then P = H(λ(t)) for a rational linear form λ
  and an irreducible H ∈ Q[X] of degree m ≥ φ(d) ≥ 2, whose roots generate a field containing Q(ζ_d). Every π_k is linear
  whenever deg P = 2, whenever deg P < 2φ(d), and whenever r = 1.
- **(e) The case of an irreducible level set.** If g − ζ_1 is irreducible over Q̄, then P = c·Φ_d(g).

**Corollary B2′ (a Landau-type obstruction).** Suppose a family's top node P takes infinitely many distinct prime values at
integer points. A construction that evaluates one fixed family at infinitely many points with distinct primes needs this.
- **If P has only linear components over Q̄** (for example deg P = 2, deg P < 2φ(d), or r = 1): write λ(Z^r) = λ₀Z. Then the
  one-variable integer-valued polynomial m ↦ H(λ₀m), of degree ≥ 2, takes infinitely many prime values. Restricted to a suitable
  residue class m ≡ c (mod D), it becomes a polynomial with integer coefficients that still takes infinitely many prime values.
  That is a case of Bunyakovsky's conjecture, and no case of degree ≥ 2 is known.
- **If P is in case (e):** c·Φ_d(u) is prime for infinitely many integers u = g(t). That is a statement of the same
  Bunyakovsky type, open for every d ≥ 3.
- **A quadratic top node** has m = 2, so φ(d) = 2 and d ∈ {3, 4, 6}. It is H(λ(t)) with H an irreducible quadratic with no real
  root, whose roots generate Q(√−3) or Q(i). A family whose quadratic top node takes infinitely many prime values would
  therefore give infinitely many primes of the form an² + bn + c, as in Landau's n² + 1 problem.

*Proof.*
- **(a)** P is squarefree over Q̄: gcd(P, ∂P/∂t_l) = 1 for some l with ∂P/∂t_l ≠ 0, and gcds do not change under field
  extension. The Galois orbit of one factor π_1 gives a
  rational divisor of P, so it is all of P. Over Q(ζ_d), Φ_d(g) = ∏_ζ (g − ζ), so each π_k divides one g − ζ_k. It divides no
  other, since the difference of two of these is a non-zero constant. Applying σ ∈ Gal(Q̄/Q) sends the pair (π_k, ζ_k) to
  (σπ_k, σζ_k). The image of k ↦ ζ_k is a Galois orbit of primitive d-th roots, hence all φ(d) of them, and all fibres have the
  same size. φ(d) is even for d ≥ 3, the π_k are conjugate and so have equal degree, and deg P = m·deg π_1.
- **(b)** At a common zero z, g(z) = ζ_k = ζ_l.
- **(c)** Embed Q̄ in an algebraic closure of L. A zero z ∈ L^r of P is a zero of some π_k, so g(z) = ζ_k. But g(z) ∈ L, since g
  has rational coefficients. Moreover:
  - the roots of unity in Q_p are those of order dividing p − 1 for odd p, and ±1 for p = 2;
  - a nonsingular zero mod p would lift to Z_p by Hensel's lemma;
  - boundedness follows from compactness of Z_p^r.
- **(d)** Hyperplanes with different ζ are disjoint, by (b), hence parallel. Since there are at least two values of ζ, all the
  π_k have one common direction. Galois invariance makes that direction rational. So π_k = c_k(λ − β_k) with λ a homogeneous
  rational linear form, and P = c′∏(λ − β_k) = H(λ). H has rational coefficients, because λ can be completed to a rational
  linear coordinate system. An automorphism fixing β_1 fixes π_1 up to a scalar, hence fixes ζ_1, so Q(β_1) ⊇ Q(ζ_d). The degree
  conditions:
  - if deg P < 2φ(d), then m ≥ φ(d) forces deg π_k = 1;
  - in one variable, every π_k is linear.
- **(e)** π_1 divides the irreducible g − ζ_1, so it is associate to it. Its conjugates are associate to the g − ζ, ζ running over
  all primitive d-th roots, so P = c·∏_ζ(g − ζ) = c·Φ_d(g).
- **Corollary, linear components.** P(t) = H(λ(t)) is an integer for every t ∈ Z^r, and λ(Z^r) = λ₀Z for some rational λ₀ > 0,
  so G(m) = H(λ₀m) is integer-valued. Since P takes infinitely many distinct prime values, λ takes infinitely many values λ₀m,
  and G is prime at each of them. An integer-valued G of degree n satisfies n!·G ∈ Z[X]. So for D = n!, every G(Dm + c) has
  integer coefficients, and one residue class c holds infinitely many of the primes.
- **Corollary, case (e).** P(t) = c·Φ_d(g(t)), and g(t) takes infinitely many integer values u where P is prime. ∎

**Credit.** The structure in (a) is Capelli's theorem on the factors of f(g(t)) (A. Capelli, 1897; in this norm form in
A. Schinzel, *Polynomials with Special Regard to Reducibility*, CUP 2000). It is classical. What is new here, as far as we found,
is its use for #1060:
- the local test and the one-variable reduction for the top node;
- Theorem B1 for general exponents.

The closest published precursor is cubres/erdos-1060-research, `cubefree_parametric_template_obstructions.md`, Proposition 1. It
excludes families built entirely from affine forms when every exponent is at most 2. A different and independent obstruction,
for packings of collision pairs, appeared on 30 December 2026 in rolottr/erdos-1060-divisor-fibers-1e18 (version 0.2.0).

**Remark (limits).** (d) does not extend to every irreducible divisor P of Φ_d(g). Take

  g = x²y² − x³y − xy³ + x² − y² − 1.

Then g − ω = (1 + xy + ωx²)((−1 + xy − y²) + ω(−1 + xy)), where ω = e^{2πi/3}, and Φ_3(g) = P_1·P_2 with

  P_1 = y⁴ − xy³ + x²y² + y² − 2xy + 1  and  P_2 = x⁴ − x³y + x²y² − x² + 2xy + 1.

- **Irreducibility.** Over Q(ω), P_2 is the norm of π_1 = 1 + xy + ωx², and P_1 the norm of π_2 = (−1 + xy − y²) + ω(−1 + xy).
  Each π_i is a non-degenerate conic, hence irreducible over C. Neither is a scalar multiple of a rational polynomial. So P_1 and
  P_2 are irreducible over Q, and each splits into two conics over Q̄.
- **Not one-variable.** Neither P_i has the form F(q) with deg F ≥ 2. If it had, its top-degree part would be a constant times a
  power of q's top-degree part. But y²(x² − xy + y²) and x²(x² − xy + y²) are not squares, since x² − xy + y² has non-zero
  discriminant.

So we do not claim that every polynomial family implies a case of Bunyakovsky's conjecture. This example is not shown to be the
top node of any collision family.

### Theorem B3 (odd families)

**(a) No Φ_3 two-cycles.** Let g_1, g_2 ∈ Q[t] be coprime and non-constant, with g_1 | Φ_3(g_2) and g_2 | Φ_3(g_1). Then, up
to order, (g_1, g_2) = (−Φ_6(s)/2, −Φ_3(s)/2) for some s ∈ Q[t]. In particular g_1 + g_2 = −1 − s² ≤ −1, so g_1 and g_2 are
never both positive.

**(b) Degree 4 is needed.** In an odd family, choose one parent for each differing node. Every cycle of this parent map contains
a node of degree ≥ 4, and every two-cycle has an edge with label d ≥ 5. So no odd family has all its differing nodes quadratic; by
Theorem B1 alone, they could all have been quadratic.

*Proof of (a).*
- **The conic.** Modulo g_1, Φ_3(g_1) ≡ 1, and likewise modulo g_2. So g_1g_2 divides Φ_3(g_1) + Φ_3(g_2) − 1, and
  (X, Y) = (g_1, g_2) solves X² + Y² + X + Y + 1 = kXY for some k ∈ Q[t].
- **k is constant (Vieta descent).** Suppose deg k > 0, and take a solution with X, Y non-constant and deg X ≥ deg Y.
  - Equal degrees n are impossible. The right side has degree deg k + 2n > 2n. On the left, the top-degree part of X² + Y² is
    a sum of squares of two non-zero real forms, which is non-zero, so the left side has degree exactly 2n.
  - So deg X > deg Y. The other root X′ = kY − 1 − X = Φ_3(Y)/X has degree 2·deg Y − deg X < deg Y.
  - (Y, X′) solves the same equation. X′ is not constant: if X′ = c, the equation read modulo Y gives Y | Φ_3(c), a non-zero
    rational, so Y would be constant.
  - So (Y, X′) is a non-constant solution of smaller total degree. This descent cannot go on forever, so k is a constant.
- **The constant conics.**
  - k = 1: X² − XY + Y² + X + Y + 1 = 0 is a pair of complex conjugate lines meeting in one point. The image of t ↦ (g_1, g_2)
    is irreducible, so it lies on one line. Since g_1, g_2 have rational coefficients, it lies on the conjugate line too, hence
    at the intersection point, and g_1, g_2 would be constant.
  - k = −2: (X + Y)² + (X + Y) + 1 = 0, so g_1 + g_2 would be the non-rational constant ω or ω̄.
  - k ∉ {1, −2, 2}: the conic is smooth with two points at infinity, so its affine part is isomorphic to C^×. A polynomial map
    from C^r to C^× is constant, since the units of C[t] are constants; so g_1, g_2 would be constant.
  - For k = 2, (X − Y)² + X + Y + 1 = 0. Put s = X − Y; then X + Y = −1 − s², which gives the stated pair. ∎

*Proof of (b).*
- **Quadratic nodes on a cycle.** Every differing node of an odd family has a parent edge with odd label d ≥ 3 (Lemma 0), so the
  parent map has a cycle. Suppose every node on a cycle is quadratic.
  - B2(a) gives φ(d) | 2, so d = 3.
  - B2(d) gives g_i = H_i(λ_i) with λ_i rational and linear.
  - The parent is constant on each component {λ_i = α} of g_i, which forces λ_parent = κλ_i + ν.
- **The invariant W.** So all nodes on the cycle are quadratics c_i((s − u_i)² + W_i) in one variable s, with c_i > 0 (positive
  at t*) and W_i > 0 (no real zero, B1). A root u_i + i√W_i of a child is mapped by its parent to a primitive cube root of unity.
  Taking real parts gives c_parent·((u_i − u_parent)² − W_i + W_parent) = −1/2, so W_i > W_parent. Going round the cycle gives
  W > W, a contradiction.
- **Degree.** So some node on the cycle is not quadratic. Its degree is even (Theorem B1), hence ≥ 4.
- **Two-cycles.** In a two-cycle both nodes are positive at t*, and distinct nodes are coprime. If both labels were 3, part (a)
  would give g_1 + g_2 ≤ −1. Labels are odd, so one label is ≥ 5. ∎

Example: Φ_3(2t² − t + 1) = (t² − t + 1)(4t² + 3). Here W rises from 7/16 to 3/4. Oddness is needed: in the general case
s² + s + 1 | Φ_6(s² + 1) and s² + 1 | Φ_4(s² + s + 1) form a two-cycle. The Φ_3 two-cycles of integers are classical: W. H. Mills,
Pacific J. Math. 3 (1953) 209–220, Theorem 3, applied to #1060 by cubres. Part (a) is the polynomial version.

## What this does not do

- It gives no unconditional disproof, and no proof that f is unbounded.
- It gives no proof of the conjectured bound, and nothing for odd n beyond Theorem B3.
- Part B says that one kind of construction needs a prime-values statement nobody can prove today. It does not say that no other
  construction works. Non-polynomial sources of primes, such as Mersenne primes in Part A, are outside it.

## Provenance and checks

- **How it was found.** Found by AI agents (Anthropic's Claude) in an automated research harness on 29–30 December 2026. Three
  rounds of independent attempts were each checked by a hostile AI referee, who re-ran the computations with their own
  programs. Every attempt used here was marked sound.
- **Prior art.** Literature searches covered:
  - the erdosproblems.com page, forum and claims;
  - erdosproblemaday.com and erdosproblems.ai;
  - OEIS;
  - the GitHub repositories on #1060;
  - Zenodo, arXiv and Hexagon.

  They are listed in `CHECKS.md`. They found the sources credited above, and nothing containing Theorem A's exact count,
  Corollaries A1–A2, Theorem B1 for general exponents, B2(c)–(d) for this problem, or B3. That does not mean these are new.
- **Scripts.** `check_records.py` checks Part A as described there. `check_barrier.py` checks only the explicit identities and
  examples quoted in Part B, not its theorems.
- **Review.** A further hostile AI referee read this write-up and both scripts before publication, and wrote its own checks. It
  found no false statement, and its 16 corrections of precision, wording and credit are made. Not reviewed by a mathematician.
  Part B is proved on paper only, with no Lean formalization.
