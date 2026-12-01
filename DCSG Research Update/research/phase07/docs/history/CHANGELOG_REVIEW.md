# Change log and proof provenance — 2026-11-19

## New/edited overlay files

- Added `tests/independent_hierarchy_audit.py` — exact event-driven P-row solver, rolling-hash window candidate search with exact equality, complete start bridge; 22 endpoint cases tested.
- Added `tests/independent_boundary_audit.py` — independently reproduces 20 stated first adjacent failures across the ten nontrivial intervals, including `(A=21846,k=20026,n=83746)`.
- Added `tests/independent_universal_audit.py` — checks universal recursion/row shapes/runs to n=3000 and the special `m>=k-1` family.
- Preserved prior `tests/independent_b_audit.py` — existing 21 Theorem B checks were rerun.
- Added `paper/appendices/technical_supplement.tex` and `finite_state_bound.tex` — rigorously derived basic parameter-dependent state bound and no-next-move proposition; no original theorem claim.
- Added six reproducible diagrams from recurrence; figure-generator script and status notes.
- Added educational guides, source-to-literature comparison, open-problem agenda, ISEF rules guidance, study exercises, student contribution template, research log, and exact status table.
- Added CI workflow for independent endpoint/small-case regression, configured to avoid main-branch push triggers.
- Prepared three minimally scoped text patches for `src/fast_solver.py`, `paper/README.md`, and repository `README.md`.

## Proofs changed

**None of the canonical theorem A/B/C mathematical statements or certificates were modified.** The technical supplement contains separate auxiliary propositions and clearly labels their non-original status. Original source results have not been fabricated or upgraded from conjecture.

## Bugs/overclaims found

1. `src/fast_solver.py` claims an unconditional O(N) runtime from full-row density O(1/k); invalid for `m>=k-1`, when every row is full. Patch and proof provided.
2. `paper/README.md` repeats its compilation paragraph twice. Minimal deletion patch provided.
3. Current main `paper/main.tex` metadata is dated Oct. 9, 2026 despite later j13 work; author/date/history should be reviewed before release. No automated overwrite.

## Work NOT performed

- No GitHub branch or commits: connected GitHub integration rejected branch creation with 403.
- No original entire GitHub tree packaged: this ZIP is an ADDITIVE overlay, not a clone or exact replacement.
- No original `src/verify_package.py` run (requires full repository in executable filesystem).
- No independent full regeneration of 10,323 pair certificates; independent endpoints are exact.
- No uniform symbolic upper-endpoint theorem, global originality proof or student-authored submission-ready materials.

## Merge sequence

1. `git checkout -b audit-2026-11-19` in the actual clone; preserve main.
2. Copy overlay `tests/`, `docs/`, `figures/`, `.github/` and `paper/appendices/` into clone, without deleting source paths.
3. Review and apply patches individually with `git apply --check patches/*.patch` followed by separate `git apply ...` (or edit manually if the source has changed). Do not assume patches will apply cleanly against future revisions.
4. Run `python tests/independent_hierarchy_audit.py --extended`, `python src/verify_package.py`, `python src/check_j13_evidence.py`, `python src/sync_manuscripts.py --check`, and TeX compilation; examine differences before any changes to main.
5. Record reviewer identity, run environment, output hashes and proof notes; open a PR for team review. Never replace the existing repository by uploading this overlay alone.
