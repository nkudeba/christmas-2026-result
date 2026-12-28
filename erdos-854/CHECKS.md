# Checks: Erdős #854 at k = 46

## What is claimed

Every even g from 2 to 660 is a gap between consecutive integers coprime to 199#, the product of the first 46 primes;
`witnesses_k46.txt` holds one witness for each g. With the published value A048670(46) = 660 (no longer gap exists), this gives
F(46) = 662. Only the first sentence is checked here; the published value is cited, not re-computed.

## Checkers in this folder

1. **`check_gaps.py`** (pure Python 3, no packages) rebuilds 199# from a sieve and checks each line from the definition with
   exact integers: both ends coprime to 199#, every integer strictly between them not coprime, inside one period; then that
   every even g in [2, 660] has a line. Self-test: a copy with one x moved and a copy with one line removed must be refused.
2. **`lean/Gaps46_1.lean` … `lean/Gaps46_6.lean`** (core Lean 4, no Mathlib, written by `lean/gen_lean.py` from the witness
   file). Each defines the prime list, proves it equal to the trial-division primes below 200 (`primesK_spec`), defines
   `IsGap x g` (gcd(x, P) = 1, gcd(x + g, P) = 1, x + g < P, gcd(x + i, P) ≠ 1 for 0 < i < g), proves `gap_g : IsGap x g`
   for each of its cells by `decide +kernel`, and collects them in one theorem `gaps_A_B`.

Output of `python check_gaps.py` (Python 3.11.6, Windows; about 1 s):

```
PASS p_46 = 199: 330 witnesses; every even g in [2,660] is a gap between consecutive integers coprime to 199#
PASS self-test: refused a copy with x of g=660 moved by 2 (g=660: an end shares a prime with 199#) and one without g=330 (no witness for g = [330])
ALL CHECKS PASSED
```

Lean 4.32.0-rc1 (x86_64 Linux, WSL, three files at a time), `lean lean/Gaps46_N.lean`, every file exit code 0:

| file | cells | wall time | Lean's output |
|---|---|---|---|
| `Gaps46_1.lean` | g = 2 … 268 (134) | 8 s | `'gaps_2_268' does not depend on any axioms` |
| `Gaps46_2.lean` | g = 270 … 380 (56) | 9 s | `'gaps_270_380' does not depend on any axioms` |
| `Gaps46_3.lean` | g = 382 … 466 (43) | 11 s | `'gaps_382_466' does not depend on any axioms` |
| `Gaps46_4.lean` | g = 468 … 538 (36) | 18 s | `'gaps_468_538' does not depend on any axioms` |
| `Gaps46_5.lean` | g = 540 … 602 (32) | 20 s | `'gaps_540_602' does not depend on any axioms` |
| `Gaps46_6.lean` | g = 604 … 660 (29) | 21 s | `'gaps_604_660' does not depend on any axioms` |

Each file also prints `'primesK_spec' does not depend on any axioms`. A copy of `Gaps46_6.lean` with the witness of g = 660
moved by 2 is refused (exit code 1, "Tactic `decide` proved that the proposition … is false").

## Earlier checks (programs not included)

- A second checker of our own, written independently of the search code, accepted the same witnesses and refused a copy with
  one x shifted and one with a g missing; the search agent's own chain checker agreed on g = 2 … 656.
- Lean files written earlier for g = 636 … 660 at 199# also passed, with no axioms.

## Reproducing the two hardest witnesses

The searches are deterministic given the seed and the start (gcc, any recent version). The third argument is a time limit in
seconds; raise it on a slower machine.

```
gcc -O2 -o lsgap search/lsgap.c && ./lsgap 46 658 1500 102 | python search/crt.py 46 658
gcc -O2 -o lswarm search/lswarm.c && ./lswarm 46 660 240 7 <x from the line "46 658 x" of witnesses_k46.txt> | python search/crt.py 46 660
```

The first finds gap 658 at iteration 93,432,634 (107 s on our machine), the second gap 660 at iteration 112,707,604 (173 s).
Each search prints one residue class per odd prime; `search/crt.py` turns them into x by the Chinese remainder theorem.

## Not checked

- A048670(46) = 660 (Hagedorn 2009) was not re-computed; the upper bound F(46) ≤ 662 rests on it.
- The step from "every even g ≤ 660 is a gap" plus that value to "F(46) = 662" is not formalized.
