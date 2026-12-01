# Research progress and change report — Phase 4

**Local date:** November 19, 2026. **Writing:** ASD-STE100-inspired, approximately 80% target. This is not certified compliance.

## Added in this revision

| New file | Purpose | Validation |
|---|---|---|
| `docs/PRIOR_ART_OVERLAP.md` | Correct novelty claims after reading Gurvich (2012) | Compared five source examples with exact DP |
| `docs/KNOWN_M0_CASE.md` | Known and attributed complementary-move proof | Checked selected finite cases |
| `docs/NOVELTY_AND_PROOF_STATUS.md` | Separate old results, team proofs, tests and conjectures | Reviewed against read source |
| `docs/SOURCE_MANUSCRIPT_EDITS.md` | Exact instructions for students to correct manuscript claims | No main-branch edits |
| `docs/UPPER_BOUNDARY_TRANSITION.md` | Conditional lemma plus six finite two-level transitions | 12 checks passed |
| `tests/prior_art_overlap_audit.py` | Reproduce older examples and the `k=57,n=419` correction | Passed |
| `tests/upper_boundary_obstruction_audit.py` | Verify row sets around upper threshold for six groups | Passed |
| `tests/audit_certificate_metadata.py` | Audit original tables, field math, uniqueness and SHA-256 | Synthetic self-test passed; full original CSV metadata independently read live via GitHub |
| `tests/run_independent_suite.py` | Run and record all overlay tests | 10/10 tests passed |
| `paper/appendices/prior_art_and_upper_boundary.tex` | Student-review technical note, not ISEF submission | pdflatex passed |
| `figures/generate_upper_boundary_figure.py` | Produce an exact six-group transition chart | Generated and inspected |

Updated `README.md`, `docs/RESEARCH_LOG.md`, `docs/CHECKLIST_STATUS.md`, `docs/LITERATURE_COMPARISON.md`, and `.github/workflows/research-audit.yml`.

## Full published certificate-field consistency check

The connected GitHub read returned 2,583 older records and 7,740 j=13 records. It checked these without changing the repository. Across all 10,323, each parameter pair was unique and matched one of the 12 stated intervals. Period, bridge, window-offset, and least-period field formulas matched. **Result: no field inconsistencies detected.**

These are metadata checks. The full 10,323 state sequences were not recomputed. The previous independent subset checks remain separate evidence.

## Mathematical contributions

- One proved, conditional one-move obstruction lemma for upper template failures.
- One proved algebraic identity `A_j = 4 A_(j-2) - 2`.
- Twelve independent finite checks showing a two-level blocker transition at `K_j` and `K_j+1` for `j=7,9,11,13,15,17`.
- A numerical correction to a prior 2012 experimental extrapolation at `D(57,1), n=419`.

No parameter-uniform second-regime theorem is claimed. The general upper-endpoint formula remains open. The numerical correction does not refute any known proven prior result.

## Before using this work in a submission

1. Student team: read Gurvich (2012) and verify the notation with an original copy.
2. Each student: reproduce and explain the `419` counterexample and one boundary transition.
3. Team: independently derive the conditional lemma and check its assumptions.
4. Mentor: review originality and the exact claims of Theorems A, B and C.
5. Team: write the final ISEF research plan, abstract, poster and citations without generative AI, as required by the 2027 rules. Disclose assistance in the research log.

## Remaining tasks

- General symbolic proof for `K_j` and the full infinite parameter intervals.
- Full independent regeneration of all 10,323 finite certificates.
- Full original repository verification suite and original paper PDF compile.
- Safe integration into a GitHub review branch (previous authorization error 403).
- Student-authored competition display and submission materials.
