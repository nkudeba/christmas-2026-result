"""Checks for the records in erdos-1060/RESULT.md (Erdos problem #1060).

f(n) = number of k with k*sigma(k) = n.  Standard library only.  Run:  python check_records.py

1. An exact fibre solver that uses no theory: every solution k divides n, and sigma(k) divides n, so a
   depth-first search over the exponents of n's primes, with sigma(q^e) factored over those primes, finds
   every solution.  It is run on n_11 (f = 11) and on n_M for every subset M of a small set of Mersenne
   exponents, and compared with 2|M| + 1.
2. A symbolic count of the solutions of k*sigma(k) = n_M for ANY set M of Mersenne primes with exponent
   >= 5.  It never forms the large numbers.  It uses Bang's theorem (2^m - 1 has a prime factor q with
   ord_q(2) = m for every m >= 2 except m = 6), which restricts the exponent of 2 in k.  It is cross-checked
   against the solver of part 1 on every small M, then run on the 50 known Mersenne exponents >= 5.
"""
import itertools
import sys

if not __debug__:
    sys.exit("run without -O: the checks use assert")

# The 52 Mersenne prime exponents known in December 2026 (GIMPS).  Only p <= 607 are proved prime here
# (deterministic Lucas-Lehmer below); for the others the primality is GIMPS's.
MERSENNE_EXPONENTS = [
    2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689,
    9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433, 1257787,
    1398269, 2976221, 3021377, 6972593, 13466917, 20996011, 24036583, 25964951, 30402457, 32582657,
    37156667, 42643801, 43112609, 57885161, 74207281, 77232917, 82589933, 136279841,
]
GADGET = {2: 4, 3: 3, 5: 1, 7: 1, 13: 1}          # 196560 = 315*sigma(315) = 351*sigma(351)


def lucas_lehmer(p):
    """True iff 2^p - 1 is prime, for an odd prime p."""
    m = (1 << p) - 1
    s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % m
    return s == 0


def is_prime_small(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def sigma_int(k):
    s, i, n = 0, 1, k
    while i * i <= n:
        if n % i == 0:
            s += i
            if i * i != n:
                s += n // i
        i += 1
    return s


def fibre(fact):
    """All k with k*sigma(k) = n, where n = prod p^e over fact = {p: e} (every p prime).  No theory used."""
    primes = sorted(fact, reverse=True)
    idx = {p: i for i, p in enumerate(primes)}
    target = [fact[p] for p in primes]

    def factor_over(x):
        v = [0] * len(primes)
        for p in primes:
            while x % p == 0:
                x //= p
                v[idx[p]] += 1
        return v if x == 1 else None          # None: a prime factor outside n, so sigma(k) cannot divide n

    choices = []                              # per prime: list of (e, vector of p^e * sigma(p^e))
    for p in primes:
        opts = []
        for e in range(fact[p] + 1):
            v = factor_over((p ** (e + 1) - 1) // (p - 1))
            if v is None:
                continue
            v[idx[p]] += e
            if all(a <= b for a, b in zip(v, target)):
                opts.append((e, v))
        choices.append(opts)

    out = []

    def dfs(i, acc, ks):
        if i == len(primes):
            if acc == target:
                out.append(dict(ks))
            return
        for e, v in choices[i]:
            new = [a + b for a, b in zip(acc, v)]
            if all(a <= b for a, b in zip(new, target)):
                ks[primes[i]] = e
                dfs(i + 1, new, ks)
        ks.pop(primes[i], None)

    dfs(0, [0] * len(primes), {})
    return out


def n_family(M):
    """Factorisation of n_M = 2^(P-1) * 196560 * prod_{p in M} (2^p - 1), P = sum(M)."""
    f = dict(GADGET)
    f[2] = sum(M) + 3
    for p in M:
        f[(1 << p) - 1] = 1
    return f


def value(fact):
    n = 1
    for p, e in fact.items():
        n *= p ** e
    return n


def symbolic_count(M):
    """Solutions of k*sigma(k) = n_M for a set M of Mersenne exponents p >= 5 (2^p - 1 prime), via Bang.

    k = 2^a 3^b 5^c 7^d 13^e prod_{p in S} M_p.  If 2^(a+1) - 1 divides n_M, Bang's theorem gives a primitive
    prime factor q of 2^(a+1) - 1 with ord_q(2) = a + 1 unless a + 1 in {1, 6}; q is 3, 5, 7, 13 (orders 2, 4,
    3, 12) or some M_p, p in M (order p).  So a + 1 lies in {1, 2, 3, 4, 6, 12} or in M.
    """
    M = sorted(M)
    assert all(p >= 5 for p in M) and len(set(M)) == len(M)
    P = sum(M)
    small_sigma2 = {0: 1, 1: 3, 2: 7, 3: 15, 5: 63, 11: 4095}          # sigma(2^a) = 2^(a+1) - 1
    A = sorted(set(small_sigma2) | {p - 1 for p in M})
    sols = []
    for a in A:
        if a > P + 3:
            continue
        for b in range(4):
            for c, d, e in itertools.product((0, 1), repeat=3):
                # M_p slots: [p in S] + [a + 1 == p] must be exactly 1, so S is forced.
                S = [p for p in M if p != a + 1]
                odd_sig = (3 ** (b + 1) - 1) // 2 * (6 if c else 1) * (8 if d else 1) * (14 if e else 1)
                two = a + sum(S)
                while odd_sig % 2 == 0:
                    odd_sig //= 2
                    two += 1
                if two != P + 3:
                    continue
                small = 3 ** b * 5 ** c * 7 ** d * 13 ** e * odd_sig
                if a in small_sigma2:
                    small *= small_sigma2[a]
                if small == 3 ** 3 * 5 * 7 * 13:
                    sols.append((a, b, c, d, e, tuple(S)))
    return sols


def main():
    print("1. Mersenne primes used by the exact solver")
    for p in MERSENNE_EXPONENTS:
        if p > 607:
            break
        assert (is_prime_small((1 << p) - 1) if p < 40 else lucas_lehmer(p)), p
    print("   2^p - 1 is prime for every listed p <= 607 (trial division for p < 40, Lucas-Lehmer above)")

    print("2. The gadget")
    assert 315 * sigma_int(315) == 351 * sigma_int(351) == 196560 == value(GADGET)
    assert 180 * sigma_int(180) == 98280
    print("   315*sigma(315) = 351*sigma(351) = 196560 = 2^4 3^3 5 7 13; 180*sigma(180) = 98280")
    # The two finite facts that finish the proof of Theorem A (h(m) > m^2 for m > 1 bounds both searches)
    odd = [m for m in range(1, 444, 2) if m * sigma_int(m) == 196560]
    allk = [k for k in range(1, 314) if k * sigma_int(k) == 98280]
    assert odd == [315, 351] and allk == [180], (odd, allk)
    print("   odd m < 444 with m*sigma(m) = 196560: [315, 351]; k < 314 with k*sigma(k) = 98280: [180]")

    print("3. f = 11")
    n11 = n_family([5, 7, 13, 17, 19])
    N = value(n11)
    assert N == 502195626431459092275897275742487094231040
    assert n11 == {2: 64, 3: 3, 5: 1, 7: 1, 13: 1, 31: 1, 127: 1, 8191: 1, 131071: 1, 524287: 1}
    sols = fibre(n11)
    assert len(sols) == 11, len(sols)
    print("   n =", N, "=", " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(n11.items())))
    print("   f(n) = 11 exactly; the 11 solutions k:")
    for s in sorted(sols, key=value):
        print("     ", " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(s.items()) if e))
    # k*sigma(k) recomputed from each factorisation, independently of the solver's bookkeeping
    for s in sols:
        k = value(s)
        sig = 1
        for p, e in s.items():
            sig *= (p ** (e + 1) - 1) // (p - 1)
        assert k * sig == N
    print("   each k*sigma(k) recomputed from its factorisation: equal to n")

    print("4. f(n_M) = 2|M| + 1: exact solver against the symbolic count, every subset M")
    small = [5, 7, 13, 17, 19, 31]
    tried = 0
    for r in range(len(small) + 1):
        for M in itertools.combinations(small, r):
            got = len(fibre(n_family(M)))
            sym = symbolic_count(M)
            assert got == len(sym) == 2 * r + 1, (M, got, len(sym))
            tried += 1
    for M in [(61,), (5, 61), (89, 107), (5, 7, 127), (13, 61, 89, 107), (5, 7, 13, 17, 19, 31, 61)]:
        got = len(fibre(n_family(M)))
        assert got == len(symbolic_count(M)) == 2 * len(M) + 1, M
        tried += 1
    print(f"   {tried} sets M (all {2 ** len(small)} subsets of {small}, and 6 larger ones): agree, f = 2|M| + 1")

    print("5. All known Mersenne exponents >= 5")
    M = [p for p in MERSENNE_EXPONENTS if p >= 5]
    sols = symbolic_count(M)
    P = sum(M)
    print(f"   |M| = {len(M)}, P = {P}; symbolic count = {len(sols)} = 2|M| + 1")
    assert len(sols) == 2 * len(M) + 1
    kinds = sorted({(a, b, c, d, e) for a, b, c, d, e, _ in sols if a + 1 not in M})
    print("   solutions with 2-exponent a not of the form p - 1:", kinds)
    # n = 2^(P+3) * 12285 * prod (2^p - 1) and prod (1 - 2^-p) > 1 - sum 2^-p > 15/16 (all p >= 5), so
    # 2^(2P+3) * 12285 * 15/16 < n < 2^(2P+3) * 12285; with 2^13 < 12285*15/16 and 12285 < 2^14 this gives
    # 2^(2P+16) < n < 2^(2P+17): n has exactly 2P + 17 bits.
    assert all(p >= 5 for p in M) and len(set(M)) == len(M)      # so sum 2^-p < sum_{j>=5} 2^-j = 1/16
    assert 12285 * 15 > 2 ** 13 * 16 and 12285 < 2 ** 14
    assert 2 * P + 17 == 1433009293
    print(f"   n = 2^{P + 3} * 3^3 * 5 * 7 * 13 * prod M_p has {2 * P + 17} bits")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
