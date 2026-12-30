# Checks: Erdős #1060

## What is claimed

Part A: f(n_M) = 2|M| + 1 for every finite set M of Mersenne primes 2^p − 1 with p ≥ 5, where
n_M = 2^{P+3}·3^3·5·7·13·∏M and P is the sum of the exponents. Two cases are singled out:
- f(n) = 11 at n = 502195626431459092275897275742487094231040;
- f(n_M) = 101 for M the 50 known Mersenne primes with p ≥ 5.

Part B: Lemma 0 and Theorems B1–B3 about polynomial collision families, proved on paper in `RESULT.md`.

## Checkers in this folder

1. **`check_records.py`** (Python 3, standard library only; it refuses `python -O`).
   - It proves 2^p − 1 prime for the listed p ≤ 607: trial division for p < 40, Lucas–Lehmer above.
   - It checks the gadget 315·σ(315) = 351·σ(351) = 196560, and runs the two finite searches that finish the proof of
     Theorem A: the odd m < 444 with h(m) = 196560 are 315 and 351, and the only k < 314 with h(k) = 98280 is 180.
   - It runs a **theory-free exact fibre solver** on n_11, then recomputes k·σ(k) for each of the 11 solutions from their
     factorisations. The solver searches depth-first over the exponents of n's primes, with σ(q^e) factored exactly over those
     primes. It is complete, because every solution k divides n and σ(k) divides n.
   - It compares that solver with the **symbolic case analysis** of Theorem A's proof on 70 sets M:
     - all 64 subsets of {5, 7, 13, 17, 19, 31};
     - {61}, {5, 61}, {89, 107}, {5, 7, 127}, {13, 61, 89, 107} and {5, 7, 13, 17, 19, 31, 61}.
   - It runs the symbolic count on the 50 known exponents ≥ 5, and proves the bit count of that n by explicit bounds.
2. **`check_barrier.py`** (Python 3, standard library only; exact rational arithmetic). It checks the explicit polynomial
   identities that Part B quotes:
   - the Φ_3 two-cycle pair of Theorem B3(a) and its conic;
   - the even-case two-cycle;
   - Φ_3(2t² − t + 1) = (t² − t + 1)(4t² + 3);
   - the values W = 7/16 and 3/4 in that example;
   - the local test B2(c) on that example, for primes below 2000;
   - the two-variable factorisations of the Remark over Z[ω];
   - that P_1 and P_2 are norms of non-degenerate conics and so irreducible over Q;
   - that their top-degree parts are not squares.

   It does not check the theorems themselves. Those are proved on paper only.

Output of `python check_records.py` (Python 3.11.6, Windows; about 1 s):

```
1. Mersenne primes used by the exact solver
   2^p - 1 is prime for every listed p <= 607 (trial division for p < 40, Lucas-Lehmer above)
2. The gadget
   315*sigma(315) = 351*sigma(351) = 196560 = 2^4 3^3 5 7 13; 180*sigma(180) = 98280
   odd m < 444 with m*sigma(m) = 196560: [315, 351]; k < 314 with k*sigma(k) = 98280: [180]
3. f = 11
   n = 502195626431459092275897275742487094231040 = 2^64 * 3^3 * 5 * 7 * 13 * 31 * 127 * 8191 * 131071 * 524287
   f(n) = 11 exactly; the 11 solutions k:
      2^18 * 3^2 * 5 * 7 * 31 * 127 * 8191 * 131071
      2^16 * 3^2 * 5 * 7 * 31 * 127 * 8191 * 524287
      2^12 * 3^2 * 5 * 7 * 31 * 127 * 131071 * 524287
      2^6 * 3^2 * 5 * 7 * 31 * 8191 * 131071 * 524287
      2^4 * 3^2 * 5 * 7 * 127 * 8191 * 131071 * 524287
      2^18 * 3^3 * 13 * 31 * 127 * 8191 * 131071
      2^16 * 3^3 * 13 * 31 * 127 * 8191 * 524287
      2^12 * 3^3 * 13 * 31 * 127 * 131071 * 524287
      2^6 * 3^3 * 13 * 31 * 8191 * 131071 * 524287
      2^2 * 3^2 * 5 * 31 * 127 * 8191 * 131071 * 524287
      2^4 * 3^3 * 13 * 127 * 8191 * 131071 * 524287
   each k*sigma(k) recomputed from its factorisation: equal to n
4. f(n_M) = 2|M| + 1: exact solver against the symbolic count, every subset M
   70 sets M (all 64 subsets of [5, 7, 13, 17, 19, 31], and 6 larger ones): agree, f = 2|M| + 1
5. All known Mersenne exponents >= 5
   |M| = 50, P = 716504638; symbolic count = 101 = 2|M| + 1
   solutions with 2-exponent a not of the form p - 1: [(2, 2, 1, 0, 0)]
   n = 2^716504641 * 3^3 * 5 * 7 * 13 * prod M_p has 1433009293 bits
ALL CHECKS PASSED
```

Output of `python check_barrier.py` (under 1 s):

```
1. Phi_3 two-cycles in Q[s] (Theorem B3(a)): g1 = -Phi_6(s)/2, g2 = -Phi_3(s)/2
   g1 | Phi_3(g2), g2 | Phi_3(g1), g1 + g2 = -1 - s^2, and X^2+Y^2+X+Y+1 = 2XY: ok
2. Without oddness two-cycles exist: s^2+s+1 | Phi_6(s^2+1) and s^2+1 | Phi_4(s^2+s+1)
   ok
3. Phi_3(2t^2 - t + 1) = (t^2 - t + 1)(4t^2 + 3), and W rises from 7/16 to 3/4 (Theorem B3(b))
   ok
4. Local test (Theorem B2(c)) on the divisors P = t^2 - t + 1 and 4t^2 + 3 of Phi_3(2t^2 - t + 1):
   no nonsingular root mod p for every prime p < 2000 with p != 1 (mod 3)
   ok (and two simple roots for every p = 1 mod 3)
5. Remark (two variables): g = x^2y^2 - x^3y - xy^3 + x^2 - y^2 - 1
   Phi_3(g) = P1 * P2 and g - w = (1 + xy + w x^2)((-1 + xy - y^2) + w(-1 + xy)) over Z[w]: ok
   P2 = N(pi1) and P1 = N(pi2): ok
   pi1, pi2 are non-degenerate conics and not multiples of rational polynomials, so P1, P2 are irreducible over Q
   top-degree parts are y^2(x^2-xy+y^2) and x^2(x^2-xy+y^2), not squares: P1, P2 are not of the form F(q), deg F >= 2
ALL CHECKS PASSED
```

## What is not checked here

- **Primality of the large Mersenne numbers.** For p > 607 it is taken from GIMPS. On 30 December 2026, mersenne.org listed 52
  known Mersenne primes, the largest 2^136279841 − 1, none of them unverified. Corollary A2 depends on this; Theorem A and
  Corollary A1 do not.
- **Bang's theorem** (1886) is cited, not re-proved. The symbolic count relies on it. The theory-free solver does not, and the two
  agree wherever the solver can run.
- **Part B** has no formal proof.

## Independent review

- **The attempts.** The results come from three rounds of independent AI attempts, 29–30 December 2026. Each was checked by a
  hostile AI referee that re-ran every computation with its own programs:
  - Part A's family: by the round-4 referee, which used full divisor enumeration for 16 sets with r ≤ 7, and Lucas–Lehmer up to
    p = 44497;
  - Lemma 0 and B1–B3: by the round-2 and round-3 referees, which ran Gröbner-basis and factorisation checks of the examples.
- **This write-up.** A further hostile AI referee read it and the two scripts before publication. It wrote its own solver, which
  is built differently from ours, and its own sympy checks:
  - its solver confirmed f(n_M) = 2|M| + 1 on all 1024 subsets of {5, 7, 13, 17, 19, 31, 61, 89, 107, 127};
  - it re-verified Lucas–Lehmer up to p = 3217;
  - it found no false statement.

  Its 16 corrections, on precision, the scripts, wording and credit, are made in this version.

## Prior-art searches

The searches were done on 29–30 December 2026, last on 30 December from about 16:00 to 17:30 UTC.
- **Problem sites:** erdosproblems.com/1060 with its forum thread and proof-claims page; erdosproblemaday.com (problem page,
  working report, the eight #1060 submissions); erdosproblems.ai (page, API, wiki).
- **OEIS:** A327153, A212490 (text, drafts, history), A337875.
- **GitHub repositories:**
  - cubres/erdos-1060-research;
  - spiderduckpig/erdos-1060-conditional and erdos-1060-lean;
  - jvvk/mathematics;
  - Javilop/erdos-1060-divisor-fibers;
  - srfahd/erdos-1060;
  - backlands420/erdos-1060-least-six-solutions;
  - rolottr/erdos-1060-divisor-fibers-1e18;
  - lefttosolve2/open-math-agents;
  - 1337isnot1337/solved-conjectures;
  - repository searches for "erdos 1060", "1060 sigma", "kσ(k)" and "A212490".
- **Papers:** the Kominers PDF; Hexagon (hexagonmath.org) and arXiv searches; Zenodo searches. On 30 December Zenodo refused
  automated access, so DataCite's index of Zenodo DOIs was searched instead.
- **Web:** searches for the exact number n_11, for a(10) and a(11), and for barrier statements.

**What they found.** The sources credited in `RESULT.md`. One item appeared on 30 December and is a different statement: an
independent obstruction for packings of collision pairs, in rolottr/erdos-1060-divisor-fibers-1e18 v0.2.0. The searches found
no source containing Theorem A's exact count, f = 11 below 4.25·10^212, f ≥ 53, or Part B's statements for #1060. That does not
mean these are new.
