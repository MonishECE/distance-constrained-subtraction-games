# Safe GitHub integration of the Phase 10 addendum

**Repository:** `MonishECE/distance-constrained-subtraction-games`.

**Access status:** An earlier attempt to create a GitHub working branch through the connected GitHub integration returned HTTP 403. No remote changes were made. Do not write to `main` to bypass this failure.

## Recommended branch layout

Create the branch `research/phase10-first-loss` from the latest `main` only after the repository owner grants working-branch access, or create the branch locally and push with an authorized user account.

Add the files as follows:

| Phase 10 file | Suggested location in the repository |
|---|---|
| `docs/FIRST_LOSS_THEOREM.md` | `docs/phase10/FIRST_LOSS_THEOREM.md` |
| `docs/EARLY_HEAP_STRIP.md` | `docs/phase10/EARLY_HEAP_STRIP.md` |
| `docs/CHECKLIST_AND_NEXT_THEOREM.md` | `docs/phase10/CHECKLIST_AND_NEXT_THEOREM.md` |
| `paper/phase10_first_loss_theorem.tex` | `paper/appendices/phase10_first_loss_theorem.tex` |
| `src/game_solvers.py` | `research/phase10/game_solvers.py` |
| `tests/test_first_loss.py` | `research/phase10/tests/test_first_loss.py` |
| `tests/test_early_strip.py` | `research/phase10/tests/test_early_strip.py` |
| `reports/*.json` | `research/phase10/reports/` |

The test scripts assume `src/game_solvers.py` relative to their own folder. If the files are moved to `research/phase10/`, keep `src/` and `tests/` subfolders together. Do not move the test scripts into the original top-level `tests/` without correcting their import path.

## Review before merge

1. Compare the new theorem with `paper/theorems/theorem_C.tex` and the run-hierarchy proof. Check every assumption.
2. Run `python research/phase10/tests/test_first_loss.py` and `python research/phase10/tests/test_early_strip.py`.
3. Run the original repository test command `python src/verify_package.py`.
4. Compile the canonical paper and the new appendix. Check for duplicate theorem numbering, incorrect references, and unsupported novelty claims.
5. Open a pull request. Ask the student authors and a mathematics reviewer to check it before merging.

Do not replace the original repository with this ZIP. This package is an additive technical supplement.
