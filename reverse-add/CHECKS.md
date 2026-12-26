# Checks: reverse-and-add, MathOverflow 519961 question (3)

All scripts are pure Python 3 (standard library only) and are run from this folder. They refuse to run under `python -O`
(their checks are `assert` statements).

| command | what it checks | output file |
|---|---|---|
| `python -I symbolic.py` | Proof 1: symbolic computation on digit words with runs, valid for all j ≥ 13, plus exact arithmetic for j ≤ 12 and a cross-check of the words against exact arithmetic | `symbolic.out` |
| `python -I pumping.py` | Proof 2: duplication lemma, induction from J = 14, exact arithmetic for j ≤ 13 (shares no code with Proof 1) | `pumping.out` |
| `python -I family_exact.py 400` | Evidence: exact integer check of the statement for j = 0..400 | `family_exact.out` |
| `python -I fuzz_symbolic.py` | Test of Proof 1's engine on 3,000 random words against exact arithmetic | `fuzz_symbolic.out` |

## Outputs when packaging (26 December 2026, Python 3.11.6, Windows)

All four exited 0. Their outputs are byte-identical to the outputs recorded when the proof was written. Key lines:

- `symbolic.py`: `side conditions: 113  all hold for every j >= 13`; `exact check of 0 <= j < 13 : ok`;
  `symbolic words agree with exact T^i(m_j), i <= 28, for 123 values of j from 13 to 2026`;
  `PROVED: for every k >= 5 there is n = T(m) with exactly k trailing zeros, >= 2k+2 digits, T^i(n) not ending in 0 for i = 1..26 and T^27(n) ending in 0.`
- `pumping.py`: `conditions hold at J = 14`; `exact check for 0 <= j < 14 : ok`;
  `x_i(j+1) = dup(x_i(j), g_i) agrees with exact arithmetic for i <= 28 and 61 values of j >= J`; `PROVED (second proof): ...`
- `family_exact.py 400`: `j = 0..400: 0 failures`
- `fuzz_symbolic.py`: `trials 3000, accepted steps 36000 chains cut by a refused step 0 mismatches 0`
- `python -O symbolic.py`: `refusing to run under python -O: the checks are assert statements`

## AI referee (summary; transcript not included)

An AI referee (Claude, separate session, instructed to be hostile) checked the proof on 25 December 2026. Verdict: **the proof is complete
for all j ≥ 0, as a computer-assisted proof**; no mathematical gap and no false statement found.

- Before opening our scripts it wrote its own exact check (0 failures for j = 0..599, first zero step 27 for every j) and its own
  all-j symbolic argument (226 side conditions, valid for j ≥ 14), which derives the same 28 words as `PROOF.md`, with 0 mismatches
  against exact arithmetic at 202 values of j.
- It reran both proof scripts (output byte-identical) and read them line by line.
- It ran about 25 mutations of the two scripts (wrong carry, no run peeling, wrong sort key, dropped conditions, wrong family digit,
  false claims). All were caught except where the mutated branch never fires on this family, which `PROOF.md` states.
- Its one serious point: the scripts did not refuse `python -O`. Both now do. A note about one mutation test was also corrected.
- It did not check the asker's own theorem (the other half of "26 is exactly right"), the cases k ≤ 4, or novelty.

Not done: no Lean proof; no review by a mathematician.
