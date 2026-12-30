# Computer-checked results (December 2026)

Five results from 25 December 2026 (1–5), two added on 28 December 2026 (6–7) and one on 30 December 2026 (8).

**Disclosure.** Found and written by AI agents (Anthropic's Claude) in an automated research harness, checked by Lean where stated,
by independent programs and by AI referees. Not reviewed by a mathematician. Prior-art searches found nothing, which does not mean
the results are new.

Each folder holds the write-up, the programs and data needed to check it, and a `CHECKS.md` that says what was checked, by what,
and what the checks printed when this package was made.

## The results

**1. `wythoff-mod3/`: a Wythoff-like game on a + b ≡ 0 (mod 3), MathOverflow 519988.** Positions are pairs (a,b) of non-negative
integers with 3 | a + b; a move subtracts (3k,0), (0,3k), (2k,k) or (k,2k), k ≥ 1; the player who cannot move loses. We prove that
f(a,b) = (a − 2b)/3 is a bijection from the P-positions onto ℤ, and that −m is attained in a row b ≤ 3m + 2. The question
(https://mathoverflow.net/questions/519988) already showed injectivity and that every value ≥ 0 is attained, and asked about the
negative values. *Status:* complete proof on paper (`PROOF.md`) and in Lean 4 + Mathlib (`lean/WythoffMod3.lean`, theorems
`f_bijOn` and `negative_early`, standard axioms only); two independent brute-force programs; AI referee: correct.

**2. `arcs/`: three (n,r)-arcs one point above the table.** A (205,12)-arc in PG(2,19) (five pairwise inequivalent ones), a
(222,14)-arc in PG(2,17) and a (168,11)-arc in PG(2,17). S. Ball's *Table of bounds on three dimensional linear codes or (n,r) arcs
in PG(2,q)* (http://web.mat.upc.edu/simeon.michael.ball/codebounds.html, page dated 14 December 2026) lists 204, 221 and 167 as the
largest known; the previous entries are due to Braun, Kohnert and Wassermann (2005), Daskalov, and Braun (arXiv:1808.02702), as
credited in that table. The arcs were found by searching unions of group orbits and then repairing single points. *Status:* checked
by two independent checkers included here; prior-art searches did not cover zbMATH, MathSciNet or Google Scholar.

**3. `saw-laves/`: self-avoiding walks on the eight Laves lattices.** Certified upper bounds on the connective constant below the
published ones on all eight lattices (e.g. Cairo lattice μ ≤ 2.1535751, published 2.16832), and five better lower bounds (e.g.
D(4,6,12) ≥ 4.4717456, published 4.46305). The published values are from S. E. Alm, J. Phys. A 38 (2005) 2055–2080, which we read
only second-hand, in Table 4.1 of R. Parviainen's thesis (Uppsala, 2004); they should be checked against Alm's paper. The methods
are known (Pönitz–Tittmann; Couronné, arXiv:2211.16146; Kesten; Grimmett–Holroyd–Peres, arXiv:1307.7132, for the non-"plain" upper
bounds). *Status:* certificates accepted by two checkers with no shared code and by an AI referee's own checker; no formal proof.

**4. `percolation/`: six certified bounds for bond percolation** on three Archimedean lattices of degree 5:
p_c(3^3,4^2) ∈ [0.40873, 0.43093], p_c(3^2,4,3,4) ∈ [0.403, 0.4254], p_c(3^4,6) ∈ [0.42765, 0.44266]. The published intervals we
found are [0.3472, 0.5] for the first two (Wierman and Parviainen, U.U.D.M. Report 2002:44; Parviainen, thesis, Uppsala 2004,
Table 4.2; both read second-hand), and for (3^4,6) an upper bound of 0.5526 stated (0.5418 implied via the (3,4,6,4) bound of
Hernandez, Zenodo record 25114722). Method: a path version of Wierman's substitution method, ending at the square lattice at 1/2 or
at isoradial models (Grimmett–Manolescu). *Status:* checked by an exact (integer and fraction) checker and by an AI referee's
independent program; a Chen–Wierman abstract that may be relevant was not read. The full certificates (about 600 MB) are not
included; scripts rebuild them.

**5. `reverse-add/`: MathOverflow 519961, question 3.** With T(x) = x + reverse(x) in base 10, for every k ≥ 5 the number
n = T(m_{k−5}), where m_j = 7 4^j 701041339892 5^j 3 (a^j: the digit a written j times), has exactly k trailing zeros and 2k + 5
digits, T^1(n), …, T^26(n) do not end in 0, and T^27(n) does. So the bound 26 in the question
(https://mathoverflow.net/questions/519961; the asker's repository
https://github.com/dimitarpetkovdimitrov/196-palindrome-reverse-and-add-trailing-zeros lists sharpness for every k ≥ 5 as not
proven) cannot be raised for any k ≥ 5. *Status:* computer-assisted proof in two independent ways (symbolic digit words; a
duplication lemma); AI referee: complete. Not in Lean. The asker's own theorem (the other half of "26 is exact") is not re-checked.

**6. `erdos-854/`: Erdős problem #854 at k = 46, F(46) = 662.** F(k) is the least even g that is not the difference of
two consecutive integers coprime to p_k#, the product of the first k primes (OEIS A389839; https://www.erdosproblems.com/854
asks how F(k) grows, which stays open). We give a witness for every even gap from 2 to 660 at 199# = p_46#, so F(46) ≥ 662.
With the published value of Jacobsthal's function at 199#, 660 (A048670; T. R. Hagedorn, Math. Comp. 78 (2009) 1073–1087,
not re-computed by us), no gap of 662 exists, so F(46) = 662. The best public bound we found before was F(46) ≥ 636.
*Status:* every witness checked from the definition in Python and in core Lean 4 (`decide +kernel`, six files, no axioms);
the upper bound is a citation; the step between is the one-line argument above, not formalized.

**7. `arcs-q23-q29/`: four (n,r)-arcs one point above the best values we found.** m_14(2,23) ≥ 293, m_17(2,23) ≥ 362 and
m_18(2,23) ≥ 388, where Table 3 of M. Braun, J. Combin. Des. 27 (2019) 682–687 (arXiv:1808.02702) lists 291, 361 and 387;
and m_17(2,29) ≥ 454, where A. Dospayev's Zenodo dataset (doi:10.5281/zenodo.25132303, version 1.6 of 12 December 2026)
gives 453. Found like the arcs of result 2: unions of orbits of a prescribed group, then point-level repair. *Status:* checked
by the same two independent checkers as result 2; prior-art searches did not cover MinT, zbMATH, MathSciNet or Google Scholar.

**8. `erdos-1060/`: Erdős problem #1060, exact counts for a family of large fibres, and a barrier for polynomial
constructions.** f(n) counts the k with kσ(k) = n (OEIS A327153). https://www.erdosproblems.com/1060 asks whether
f(n) ≤ n^{o(1/log log n)}; that stays open, and nothing here settles it.
- **Part A.** For every finite set M of Mersenne primes 2^p − 1 with p ≥ 5, n_M = 2^{P−1}·196560·∏M (P the sum of the exponents)
  has exactly 2|M| + 1 solutions. The family appears to be D. Suteu's; his 2020 bound for f = 9 in A212490 is one member. Two
  members are larger than any published fibres we found:
  - f(n) = 11 at n = 502195626431459092275897275742487094231040 ≈ 5.02·10^41. The only published n with f(n) = 11 we found is
    about 4.25·10^212.
  - f(n) = 101 at an explicit n of 1,433,009,293 bits, from the 50 known Mersenne primes with p ≥ 5. The largest fibre we found
    published is f ≥ 52 (S. D. Kominers).
- **Part B.** Take a construction of collisions from simultaneous prime values of integer polynomials, given by a polynomial
  identity. We expect, without having checked it, that Brian Yu's conditional disproof is one. Then:
  - every differing polynomial is strictly positive on R^r, of even degree;
  - the top one divides Φ_d of another with d ≥ 3, so it is reducible over Q̄ and has no zero over R, or over Q_p for
    p ≢ 1 (mod d);
  - if it is quadratic, or more generally has linear components, the construction needs infinitely many prime values of a
    one-variable polynomial of degree ≥ 2, a case of Bunyakovsky's conjecture;
  - odd families need a node of degree ≥ 4.

  The underlying algebra is Capelli's theorem.
- *Status.*
  - Part A is checked by a theory-free exact solver and by a symbolic case analysis that uses Bang's theorem. Primality of the
    Mersenne numbers with p > 607 is taken from GIMPS.
  - Part B is proved on paper; its examples are checked by script; it is not in Lean.
  - Two AI referees (one for the attempts, one for this write-up): no false statement found.

## Credits

The questions are by the askers of MathOverflow 519988 and 519961 (links above). The tables and papers improved on are those of
S. Ball, M. Braun, R. Daskalov, E. Metodieva and A. Dospayev (arcs), S. E. Alm and R. Parviainen (walks), J. C. Wierman
and R. Parviainen (percolation), and T. R. Hagedorn, D. Ziller and the authors of OEIS A389839 and A048670 (#854), as cited above
and in each folder. For #1060 the work built on or improved on is by S. D. Kominers, D. Suteu, B. Yu, Jandhyala, the authors of
cubres/erdos-1060-research, W. H. Mills, A. Capelli and A. Schinzel, as cited in `erdos-1060/RESULT.md`.

## How to rerun the checks

Python 3.10 or later (standard library; `percolation/` also needs NumPy), a C/C++ compiler (gcc/g++) for `saw-laves/` and for
rebuilding percolation certificates, and for the Lean proofs Lean 4.32.0-rc1, with Mathlib commit
`360da6fa66c1273b76b6b2d8c5666fd5ac2e3b56` for `wythoff-mod3/` (`erdos-854/` needs core Lean only). Run each command from inside
the folder named:

| folder | command |
|---|---|
| `wythoff-mod3/` | `python check_game.py`; Lean: `lake env lean lean/WythoffMod3.lean` inside a Lake project pinned to the Mathlib commit above (see `CHECKS.md`) |
| `arcs/` | `python check_arcs.py && python check_pairs.py` |
| `saw-laves/` | `bash run_checks.sh 4`, then `python3 recheck_small.py 4` |
| `percolation/` | `python -I brute_check.py .`; `sh regen.sh SS_7_lower` then `python -I check_cert.py flows/SS_7_lower` (and likewise for the other bounds) |
| `erdos-854/` | `python check_gaps.py`; Lean: `lean lean/Gaps46_1.lean` … `lean lean/Gaps46_6.lean` (each under 30 s) |
| `arcs-q23-q29/` | `python check_arcs.py && python check_pairs.py` |
| `erdos-1060/` | `python check_records.py && python check_barrier.py` (standard library only, about 1 s each) |
| `reverse-add/` | `python -I symbolic.py`, `python -I pumping.py`, `python -I family_exact.py 400`, `python -I fuzz_symbolic.py` |

## Licence

Text (Markdown write-ups and data descriptions) under Creative Commons Attribution 4.0
International (CC BY 4.0), see `LICENSE-TEXT.md`; code (Python, C, C++, shell and Lean files) under the MIT licence, see `LICENSE`.
