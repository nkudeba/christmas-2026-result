# Erdős problem #854 at k = 46: F(46) = 662

## The quantity

Let p_k# be the product of the first k primes. List the integers in [1, p_k#] that are coprime to p_k#, in increasing order.
F(k) is the least even g that is **not** the difference of two consecutive numbers in this list (OEIS A389839). For k = 46,
p_46 = 199. Erdős problem #854 (https://www.erdosproblems.com/854) asks how F(k) grows. That question stays open and nothing
here bears on it. This folder settles one value.

## Claim

**F(46) = 662.**

- **F(46) ≥ 662 (ours).** Every even g from 2 to 660 is a gap between consecutive integers coprime to 199#.
  `witnesses_k46.txt` gives one witness x per g, as a line `46 g x`. The numbers x and x + g are coprime to 199#, every
  integer strictly between them shares a prime with 199#, and x + g < 199#.
- **F(46) ≤ 662 (published, not re-run).** The longest gap between consecutive integers coprime to 199# is 660. That is
  Jacobsthal's function at 199#, A048670(46) = 660, computed exhaustively by T. R. Hagedorn ("Computation of Jacobsthal's
  function h(n) for n < 50", Math. Comp. 78 (2009) 1073–1087). So no gap of 662 exists. Our gap of exactly 660 agrees with that
  value from below.

The best public bound we found before this was F(46) ≥ 636, in the package
https://github.com/davidbp87-droid/erdos-854-primorial-gaps, which states that no exact value is claimed.

## How the witnesses were found

In the covering form, each prime p ≤ 199 other than 2 picks one residue class, and every even offset in [2, g − 2] must be
hit by some class. The witnesses come from a local search over these classes with many short random restarts (`search/lsgap.c`).
- **g ≤ 656:** a chain built by an agent of the research harness.
- **g = 658:** found by `lsgap.c` with seed 102, after six earlier runs (ours and others') missed it.
- **g = 660:** found by `search/lswarm.c`, the same search started from the classes of the 658 witness (seed 7, 173 s), after
  three cold runs had missed it.

A SAT solver (CaDiCaL), on the same covering, left every subproblem undecided.

## Status

- **Python:** `check_gaps.py`, written from the definition with exact integers, accepts all 330 witnesses. It refuses damaged
  copies.
- **Lean:** the six files in `lean/` prove, by kernel evaluation (`decide +kernel`, core Lean 4 only, no Mathlib), one witness
  per even g from 2 to 660. Each file ends in one theorem `gaps_A_B : (∃ x, IsGap x A) ∧ … ∧ (∃ x, IsGap x B)`, and Lean
  reports that none of the six depends on any axiom.
- **Not formalized:** the step from these theorems to "F(46) ≥ 662" is the one-line argument above. The upper bound is a
  citation.
- **Prior art.** Searched on 27 December 2026; none of these gives F(46) or a gap of 658 at 199#:
  - OEIS A389839 (k ≤ 12) and A048670;
  - Ziller, arXiv:2007.01808 (exhaustive to k = 44);
  - the davidbp87-droid package above;
  - Zenodo and GitHub by topic words;
  - a web search.

  **Not searched:** "ProjectForty2" and the "Erdős Frontier Atlas" (both cited by that package's README), erdosproblemaday.com
  submissions, and any unpublished tables.
- Not reviewed by a mathematician.
