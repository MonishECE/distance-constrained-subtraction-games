# Apply the Phase 9 overlay without deleting existing research

**Live GitHub status:** The original repository is readable. The connected GitHub account returned HTTP 403 when it tried to create a new branch. No remote files were changed in this work session.

## Safe local Git workflow

1. Clone the source repository on a computer that has GitHub access.
2. Create a new branch with `git switch -c phase9-zero-run-proof`.
3. Copy `docs/ZERO_RUN_OBSTRUCTION.md`, `docs/STATUS_AND_NEXT_PROOFS.md`, and `docs/LITERATURE_REVIEW_ADDENDUM.md` into `docs/`.
4. Copy `tests/test_zero_run_obstruction.py` into `tests/`.
5. Copy `paper/appendices/zero_run_obstruction.tex` into `paper/appendices/`. Keep the existing canonical manuscript unchanged until the three authors review the proof.
6. Copy `.github/workflows/phase9-structural-verification.yml` into `.github/workflows/`.
7. Run `python tests/test_zero_run_obstruction.py`.
8. Run `python src/verify_package.py` and `python src/sync_manuscripts.py --check` from the actual original repository root.
9. Only after the proofs and references have been reviewed, include the appendix with `\\input{appendices/zero_run_obstruction.tex}` in `paper/main.tex`. Compile twice with `pdflatex` from `paper/`, check the output and update the single-file Overleaf copy using the repository's synchronization script.
10. Commit only reviewed additions and open a pull request. Keep `main` unchanged until the review passes.

## What to say in the paper

Theorem: The first restricted heap is losing for each integer `k` in a zero-run exclusion interval. For odd `j>=3`, the number of these excluded parameters below `A_j-1` is exactly `2^j-(j+9)/2`.

Scope: This does not determine the upper endpoint of the positive parameter regime. It does not prove the candidate three-residue template where the first-heap test passes.

**Do not claim originality until the student authors compare the exact result with published literature.**
