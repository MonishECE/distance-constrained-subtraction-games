# GitHub integration — safe branch only

The original repository is `MonishECE/distance-constrained-subtraction-games`.

**Do not overwrite the original repository. Do not force-push. Do not delete its existing proofs or certificates.** This Phase 11 package is an additive technical supplement.

The last direct GitHub branch-creation request returned HTTP 403, `Resource not accessible by integration`. No remote source file was changed in this phase.

## Recommended integration steps

1. Open a local clone of the original repository. Keep `main` unchanged.
2. Create a new working branch called `research/phase11-second-third-loss`.
3. Copy the package into a folder such as `research/phase11_second_third_loss/` on that branch. Keep the package folder structure.
4. Run `python research/phase11_second_third_loss/tests/test_second_loss.py` and `python research/phase11_second_third_loss/tests/test_third_family0.py` from the repository root.
5. Run the original repository's own verification suite, including `python src/verify_package.py`.
6. Compile the new LaTeX notes. Then compile the *original integrated paper* from its canonical source. Check the output visually.
7. Have all student researchers review the complete proofs and the prior-work comparison. Use the correct result-status labels.
8. Commit the approved files on the working branch, push it, and request a review before merging.

The original repository's combined verification suite and integrated manuscript have **not** been run in this work session. Do not mark them complete.

The first two new theorems use earlier proved results. Preserve references to the Phase 10 first-loss theorem and the established universal run hierarchy. The third-loss theorem also uses Phase 10's pre-first-loss row bound.
