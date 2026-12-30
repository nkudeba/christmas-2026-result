"""Checks of the explicit polynomial identities in erdos-1060/RESULT.md, Part B.  Standard library only.

Run:  python check_barrier.py
The theorems of Part B are proved on paper; this script checks only the examples the text quotes.
"""
import sys
from fractions import Fraction as Fr

if not __debug__:
    sys.exit("run without -O: the checks use assert")

# ---- univariate polynomials over Q: lists of Fractions, lowest degree first ----


def norm(a):
    a = [Fr(x) for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    n = max(len(a), len(b))
    return norm([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def mul(a, b):
    if not a or not b:
        return []
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return norm(out)


def divmod_poly(a, b):
    a, b = norm(a), norm(b)
    q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        c = a[-1] / b[-1]
        k = len(a) - len(b)
        q[k] = c
        a = add(a, [-x for x in mul([0] * k + [c], b)])
    return norm(q), a


def compose(f, g):            # f(g)
    out = []
    for c in reversed(f):
        out = add(mul(out, g), [c])
    return out


def ev(f, x):
    return sum(c * x ** i for i, c in enumerate(f))


PHI3 = [1, 1, 1]              # x^2 + x + 1
PHI4 = [1, 0, 1]              # x^2 + 1
PHI6 = [1, -1, 1]             # x^2 - x + 1
S = [0, 1]                    # the variable s


def divides(a, b):
    return divmod_poly(b, a)[1] == []


def main():
    print("1. Phi_3 two-cycles in Q[s] (Theorem B3(a)): g1 = -Phi_6(s)/2, g2 = -Phi_3(s)/2")
    g1 = [Fr(-1, 2) * c for c in PHI6]
    g2 = [Fr(-1, 2) * c for c in PHI3]
    assert divides(g1, compose(PHI3, g2)) and divides(g2, compose(PHI3, g1))
    assert add(g1, g2) == norm([-1, 0, -1])           # g1 + g2 = -1 - s^2 <= -1
    # the conic X^2 + Y^2 + X + Y + 1 = 2XY holds for (g1, g2)
    lhs = add(add(add(mul(g1, g1), mul(g2, g2)), add(g1, g2)), [1])
    assert lhs == mul([2], mul(g1, g2))
    print("   g1 | Phi_3(g2), g2 | Phi_3(g1), g1 + g2 = -1 - s^2, and X^2+Y^2+X+Y+1 = 2XY: ok")

    print("2. Without oddness two-cycles exist: s^2+s+1 | Phi_6(s^2+1) and s^2+1 | Phi_4(s^2+s+1)")
    a, b = norm([1, 1, 1]), norm([1, 0, 1])
    assert divides(a, compose(PHI6, b)) and divides(b, compose(PHI4, a))
    print("   ok")

    print("3. Phi_3(2t^2 - t + 1) = (t^2 - t + 1)(4t^2 + 3), and W rises from 7/16 to 3/4 (Theorem B3(b))")
    g = norm([1, -1, 2])
    assert compose(PHI3, g) == mul(norm([1, -1, 1]), norm([3, 0, 4]))

    def W(q):                    # q = c((s - u)^2 + W): W = (4ac - b^2) / (4a^2) for a s^2 + b s + c
        c0, b1, a2 = q
        return (4 * a2 * c0 - b1 * b1) / (4 * a2 * a2)

    assert W(g) == Fr(7, 16) and W(norm([1, -1, 1])) == Fr(3, 4) and W(norm([3, 0, 4])) == Fr(3, 4)
    print("   ok")

    print("4. Local test (Theorem B2(c)) on the divisors P = t^2 - t + 1 and 4t^2 + 3 of Phi_3(2t^2 - t + 1):")
    print("   no nonsingular root mod p for every prime p < 2000 with p != 1 (mod 3)")
    primes = [p for p in range(2, 2000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    for P in (norm([1, -1, 1]), norm([3, 0, 4])):
        dP = norm([i * c for i, c in enumerate(P)][1:])
        for p in primes:
            roots = [t for t in range(p) if ev(P, t) % p == 0]
            nonsing = [t for t in roots if ev(dP, t) % p != 0]
            if p % 3 != 1:
                assert not nonsing, (P, p, nonsing)
            elif p > 3:
                assert len(nonsing) == 2, (P, p)
    print("   ok (and two simple roots for every p = 1 mod 3)")

    print("5. Remark (two variables): g = x^2y^2 - x^3y - xy^3 + x^2 - y^2 - 1")
    # bivariate polynomials over Z[w], w^2 = -1 - w: dict (i, j) -> (u, v) meaning u + v w
    def badd(A, B):
        C = dict(A)
        for k, (u, v) in B.items():
            u0, v0 = C.get(k, (0, 0))
            C[k] = (u0 + u, v0 + v)
        return {k: c for k, c in C.items() if c != (0, 0)}

    def bmul(A, B):
        C = {}
        for (i, j), (u, v) in A.items():
            for (k, l), (s, t) in B.items():
                # (u + v w)(s + t w) = us + (ut + vs) w + vt w^2, w^2 = -1 - w
                pu, pv = u * s - v * t, u * t + v * s - v * t
                key = (i + k, j + l)
                u0, v0 = C.get(key, (0, 0))
                C[key] = (u0 + pu, v0 + pv)
        return {k: c for k, c in C.items() if c != (0, 0)}

    def rat(d):                  # rational polynomial from {(i, j): integer}
        return {k: (c, 0) for k, c in d.items() if c}

    gx = rat({(2, 2): 1, (3, 1): -1, (1, 3): -1, (2, 0): 1, (0, 2): -1, (0, 0): -1})
    one = rat({(0, 0): 1})
    phi3g = badd(badd(bmul(gx, gx), gx), one)
    P1 = rat({(0, 4): 1, (1, 3): -1, (2, 2): 1, (0, 2): 1, (1, 1): -2, (0, 0): 1})
    P2 = rat({(4, 0): 1, (3, 1): -1, (2, 2): 1, (2, 0): -1, (1, 1): 2, (0, 0): 1})
    assert bmul(P1, P2) == phi3g
    pi1 = {(0, 0): (1, 0), (1, 1): (1, 0), (2, 0): (0, 1)}                    # 1 + xy + w x^2
    pi2 = {(0, 0): (-1, -1), (1, 1): (1, 1), (0, 2): (-1, 0)}                 # (-1 + xy - y^2) + w(-1 + xy)
    g_minus_w = badd(gx, {(0, 0): (0, -1)})
    assert bmul(pi1, pi2) == g_minus_w
    print("   Phi_3(g) = P1 * P2 and g - w = (1 + xy + w x^2)((-1 + xy - y^2) + w(-1 + xy)) over Z[w]: ok")

    def conj(A):                 # complex conjugation on Z[w]: w -> w^2 = -1 - w, so u + v w -> (u - v) - v w
        return {k: (u - v, -v) for k, (u, v) in A.items()}

    assert bmul(pi1, conj(pi1)) == P2 and bmul(pi2, conj(pi2)) == P1
    print("   P2 = N(pi1) and P1 = N(pi2): ok")

    # Each pi_i is a conic a x^2 + b xy + c y^2 + d x + e y + f over Q(w); non-degenerate iff the 3x3 determinant is non-zero.
    def qmul(x, y):              # Q(w) arithmetic on pairs of Fractions
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])

    def qadd(*xs):
        return (sum(x[0] for x in xs), sum(x[1] for x in xs))

    def qneg(x):
        return (-x[0], -x[1])

    def det3(m):
        t = []
        for (i, j, k), sign in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((2, 1, 0), -1), ((0, 2, 1), -1), ((1, 0, 2), -1)):
            prod = qmul(qmul(m[0][i], m[1][j]), m[2][k])
            t.append(prod if sign > 0 else qneg(prod))
        return qadd(*t)

    def conic_matrix(A):
        get = lambda key: tuple(Fr(x) for x in A.get(key, (0, 0)))
        half = lambda x: (x[0] / 2, x[1] / 2)
        a2, b2, c2 = get((2, 0)), get((1, 1)), get((0, 2))
        d1, e1, f0 = get((1, 0)), get((0, 1)), get((0, 0))
        return [[a2, half(b2), half(d1)], [half(b2), c2, half(e1)], [half(d1), half(e1), f0]]

    for name, pi in (("pi1", pi1), ("pi2", pi2)):
        assert max(i + j for i, j in pi) == 2
        dt = det3(conic_matrix(pi))
        assert dt != (0, 0), name
        # not a scalar multiple of a rational polynomial: some ratio of two coefficients is not rational
        coeffs = [tuple(Fr(x) for x in c) for c in pi.values()]
        c0 = coeffs[0]
        def ratio_rational(c):   # c / c0 in Q  <=>  c * conj(c0) / N(c0) has zero w-part
            cc0 = (c0[0] - c0[1], -c0[1])
            return qmul(c, cc0)[1] == 0
        assert not all(ratio_rational(c) for c in coeffs), name
    print("   pi1, pi2 are non-degenerate conics and not multiples of rational polynomials, so P1, P2 are irreducible over Q")

    # top-degree parts y^2(x^2 - xy + y^2) and x^2(x^2 - xy + y^2); x^2 - xy + y^2 has discriminant (-1)^2 - 4 = -3 != 0
    top = lambda A: {k: c for k, c in A.items() if sum(k) == 4}
    assert top(P1) == rat({(2, 2): 1, (1, 3): -1, (0, 4): 1}) and top(P2) == rat({(4, 0): 1, (3, 1): -1, (2, 2): 1})
    assert (-1) ** 2 - 4 * 1 * 1 != 0
    print("   top-degree parts are y^2(x^2-xy+y^2) and x^2(x^2-xy+y^2), not squares: P1, P2 are not of the form F(q), deg F >= 2")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
