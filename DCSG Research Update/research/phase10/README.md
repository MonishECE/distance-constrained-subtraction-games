# Phase 10 — A uniform first-loss theorem

**Purpose:** Continue the distance-constrained subtraction-game research from Phases 7–9. Prove one accessible positive-regime result before attempting the uniform periodicity theorem. This package is an **additive technical supplement**, not a complete replacement for the original repository.

## What is now proved

Suppose the unrestricted game's binary indicator is 1 on `c,...,a-1` and 0 at `a`. If `a<=k<2a`, `k>=2c-2`, and `k+floor((k+1)/2)>2a`, then the finite game `D(k,1)` has **first positive losing starting heap exactly `2a`**.

If the run is maximal, has length `L=a-c`, and `c>=2L+4`, the result holds for **all** `2c-2<=k<=2a-1`, while the immediately preceding value `k=2c-3` has heap `2a` winning. The already-proved universal run hierarchy turns this into **three explicit infinite parameter families**. A separate small exception covers the second family at `j=3`.

For `j=25`, family 1, the first positive losing heap is `89,478,486` for each of the `27,962,028` integers `61,516,458<=k<=89,478,485`. **This is a symbolic theorem, not 27 million computer certificates.**

A second theorem gives exact starting outcomes at `k+2,...,k+5` and exact full rows at `k+2` and `k+3` for `k>=13`.

## Read the files

- `docs/FIRST_LOSS_THEOREM.md`: formal proof and student-friendly explanation.
- `paper/phase10_first_loss_theorem.tex`: standalone mathematical appendix.
- `reports/phase10_first_loss_theorem.pdf`: compiled three-page proof note.
- `docs/EARLY_HEAP_STRIP.md`: additional exact small-offset formulas.
- `docs/CHECKLIST_AND_NEXT_THEOREM.md`: completed work, open work, and the next proof target.
- `src/game_solvers.py`: two independent exact recurrence implementations.
- `tests/test_first_loss.py`: symbolic-family examples, independent comparisons, sharp boundaries.
- `tests/test_early_strip.py`: exact near-cap row and starting-position tests.
- `reports/*.json`: reproducible results.

## Verify locally

Python 3.10+ is sufficient. No external packages are required.

```console
python tests/test_first_loss.py
python tests/test_early_strip.py
```

The compiled PDF is provided. For a new build:

```console
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=reports paper/phase10_first_loss_theorem.tex
```

## Proof status and restrictions

- **Proved:** The general first-loss theorem, the three infinite first-loss parameter families, the sharp adjacent boundary, and the near-cap outcomes.
- **Tested:** The independent direct/event solvers and parameter samples. Tests are not proofs.
- **Not proved:** The full three-residue starting-position pattern for every group, its upper-endpoint formula, and general full-state periodicity across infinite parameter families.
- **Not established:** Originality relative to the full literature.
- **Not changed:** The original GitHub `main` branch. Earlier branch creation was blocked by GitHub HTTP 403. Do not bypass this by writing directly to `main`.

Students must check the mathematics and write their own ISEF submission materials. All explanations use an ASD-STE100-inspired style; formal compliance has not been assessed.
