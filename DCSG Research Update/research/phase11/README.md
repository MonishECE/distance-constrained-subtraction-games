# Phase 11: uniform second positive losing heap

This is an **additive research supplement** to Phase 10 of the Distance-Constrained Subtraction Games project. Do not replace or delete the source repository.

## The new results

**Additional strongest result:** In the complete family-0 interval, the first THREE positive losing starting heaps are exactly `A, A+k+1, A+2k+2`. The proof also gives a symbolic empty-row band and an exact diagonal full-state row formula. Read `docs/THIRD_LOSS_FAMILY0.md` and the standalone three-page PDF.


For every odd j>=3, let x=2^j. The first two positive losing starting heaps are `A` and `A+k+1` in BOTH full parameter families:

- Family 0: `A=(5x+2)/3`, `(4x-2)/3 <= k <= A-1`.
- Family 2: `A=(11x+2)/3`, `(10x-2)/3 <= k <= A-1`.

For odd j>=5, the same conclusion holds in a LOWER SUBINTERVAL of family 1:

- Family 1 partial: `A=(8x+2)/3`, `(11x-4)/6 <= k <= 2x-3`.

These are symbolic deductions from the proven Phase 10 first-loss and universal run-hierarchy statements. Full periodicity and upper-endpoint conjectures remain OPEN.

## Files

- `docs/THEOREM_11_SECOND_LOSS.md`: exact second-loss theorem and full proof.
- `docs/THIRD_LOSS_FAMILY0.md`: symbolic third-loss and full-state diagonal-strip proof.
- `docs/HIGH_SCHOOL_GUIDE.md`: short teaching explanation.
- `docs/RESEARCH_LOG.md`: hypothesis, test, proof, correction, next target.
- `docs/CHECKLIST_STATUS.md`: honest result statuses.
- `src/second_loss.py`: independent state solvers and explicit midpoint witnesses.
- `tests/test_second_loss.py`: reproducible tests, negative controls, exact counts.
- `reports/verification.json`: machine-readable results.
- `paper/phase11_second_loss.tex`: standalone LaTeX technical note.
- `reports/phase11_second_loss.pdf`: compiled second-loss proof note.
- `paper/phase11_third_loss.tex` and `reports/phase11_third_loss.pdf`: compiled third-loss and full-state row proof.
- `tests/test_third_family0.py` and `reports/third_family0_verification.json`: third-loss independent tests.

## Reproduce

Python 3.10+, no third-party dependencies:

```sh
python tests/test_second_loss.py
python tests/test_third_family0.py
```

**Next theorem (OPEN):** Prove the fourth positive losing heap or a complete repeated-state window in family 0. The third positive losing heap is now proved symbolically. The entire periodic template remains open.

For LaTeX, run `pdflatex -halt-on-error -interaction=nonstopmode -output-directory=reports paper/phase11_second_loss.tex` twice, and the same command with `phase11_third_loss.tex` twice.

## Important limits

Two losing heaps do not establish a period. The middle family's complete second-loss behavior is not proved. Originality relative to published mathematics is still open. This supplement was later added to `main` at commit `596b48b`; it remains separate from the canonical manuscript.
