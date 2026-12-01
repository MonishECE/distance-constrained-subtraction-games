# Phase 9 research overlay — uniform zero-run obstruction

This package adds a uniform symbolic obstruction theorem, a closed-form count for every odd parameter group, and a reproducible exact counting algorithm. It supplements, but does not replace, the Phase 7 and Phase 8 research packages.

## What changed

- `docs/ZERO_RUN_OBSTRUCTION.md`: proof that every maximal universal zero-run `[a,b]` excludes all move limits `[2a-1,2b-1]`, plus a uniform formula `F_j=2^j-(j+9)/2` for every odd `j>=3`.
- `tests/test_zero_run_obstruction.py`: separate universal recurrence, four-state binary dynamic program, and direct regression checks.
- `docs/STATUS_AND_NEXT_PROOFS.md`: scope, remaining upper-boundary proof obligations, and safe integration steps.
- `docs/LITERATURE_REVIEW_ADDENDUM.md`: literature review with exact overlap limitations.
- `docs/GITHUB_INTEGRATION.md`: safe, branch-only integration instructions.
- `.github/workflows/phase9-structural-verification.yml`: automated regression tests for pull requests.
- `paper/appendices/zero_run_obstruction.tex`: mathematical appendix source, not yet inserted into the canonical manuscript.
- `reports/`: recorded output from an actual test execution.

## Verify

From this package's root:

```bash
python tests/test_zero_run_obstruction.py
```

## Important limits

**Not proved:** The all-group upper-endpoint law and positive parameter-interval theorem. Two `j=25` endpoint certificates do not prove every intermediate value. The original GitHub repository has **not** been modified. The connected GitHub integration returned HTTP 403 for creation of a new branch.

## Evidence status

- New zero-run interval theorem and closed-form rejection count: **symbolic proofs**, derived from the previously proved universal run hierarchy.
- Exact first-heap rejection counts: **proved digit-DP method + independent numerical checks**.
- General upper-endpoint formula: **conjecture**.
- Originality of the new obstruction theorem: **not established**.

Documentation follows short, ASD-STE100-inspired technical sentences. No formal compliance assessment was performed.
