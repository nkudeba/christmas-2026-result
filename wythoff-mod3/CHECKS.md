# Checks: Wythoff-like game mod 3 (MathOverflow 519988)

## 1. Lean 4 proof (`lean/WythoffMod3.lean`)

**Toolchain.** Lean `leanprover/lean4:v4.32.0-rc1` with Mathlib at commit
`360da6fa66c1273b76b6b2d8c5666fd5ac2e3b56` (https://github.com/leanprover-community/mathlib4, input revision `v4.32.0-rc1`).

**To rebuild.** In any Lake project that depends on that Mathlib commit (for example one made with
`lake new proj math` and pinned to the commit above, then `lake exe cache get`):

    lake env lean path/to/WythoffMod3.lean

To see the axioms, append these two lines to a copy of the file first:

    #print axioms WythoffMod3.f_bijOn
    #print axioms WythoffMod3.negative_early

**Output when packaging (26 December 2026), in WSL, Lean 4.32.0-rc1, wall time 42 s, exit 0, no errors, no warnings, no `sorry`:**

    'WythoffMod3.f_bijOn' depends on axioms: [propext, Classical.choice, Quot.sound]
    'WythoffMod3.negative_early' depends on axioms: [propext, Classical.choice, Quot.sound]

(Each line is printed twice because the file itself also ends with the two `#print axioms` commands.)

`f_bijOn : Set.BijOn f P Set.univ` is the full answer; `negative_early` is the bound "−m is attained in a row b ≤ 3m+2".
The definitions `Move`, `Lost`, `P` and `f` at the top of the file are the trusted part: a reader should compare them with the question.

## 2. Brute force (`check_game.py`)

Plays the game from its rules alone (each P-position marks every larger position that can move to it) and tests the claims of
`PROOF.md` on the result. Run from this folder: `python check_game.py` (optional argument: the box size, default 3000).

Output when packaging (Python 3.11.6, `python -I check_game.py`, exit 0):

    entries up to 3000: 1674 P-positions, stages up to 750, types {0: 152, 1: 9, 2: 6, 'Y': 448}, -1 to -248 all attained by stage 3m + 2, 15 of them late

## 3. AI referee (summary; transcript not included)

An AI referee (Claude, in a separate session with instructions to be hostile) checked the result on 25 December 2026. Verdict: **correct**, with presentation fixes, all made.

- Read the question and judged the Lean statement faithful to it. It proved in Lean that `Lost` is the only predicate satisfying the
  post's recursion, and evaluated small cases.
- Compiled the file (48.7 s, no errors or warnings), scanned the source for `sorry`, `axiom`, `native_decide`, `implemented_by` and
  similar escape hatches (none), and replayed the compiled file in the kernel with `leanchecker` (exit 0).
- Wrote its own brute force from the post's rules (row-by-row, not sharing code with `check_game.py`): 0 mismatches against the
  literal game on small boards; with entries up to 9100, the bound (T) holds for m = 1..3032, the gaps in (G) are 5 and 3, and
  every P-position with a ≥ b is either a Y-pair or of the form (3j+2i, 3j+i), i ∈ {0,1,2}.
- Found one false sentence in an earlier draft of the notes (a claim about which row −m appears in); it was corrected before packaging.
- Prior-art search by topic (MathOverflow, Zenodo, GitHub issues and repositories, OEIS with six term lists, arXiv): nothing found; coverage partial.

Not done: no review by a mathematician.
