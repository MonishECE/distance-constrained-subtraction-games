# Phase 5 change report

**Date:** November 19, 2026 (America/Chicago)
**Scope:** Additive research overlay. Original GitHub `main` not changed.

## Mathematical verification

1. Added an independent C++17 solver in `src/replay_hierarchy_cpp.cpp`.
2. Recalculated exact repeated-state windows and induction bridges for every
   listed parameter pair. All **10,323** checks passed.
3. Audited every C++ output record for correct parameter, period, window
   range, bridge formula, and uniqueness.
4. Compared **3,067** C++ witnesses with the earlier Python solver.
   The exact periods, starts, and bridge endpoints all agreed.
5. Added `tests/audit_cpp_replay.py` for repeatable output checks.
6. Kept the Python restartable replay code and its partial log.

These fixed-parameter proofs do not establish a new symbolic theorem for all
odd group indices. The upper-endpoint conjecture remains open.

## Source cleanup

- Added a safe source text correction tool with a read-only default.
- It prepares six small documentation changes in the original repository.
- It does not change existing theorems, source algorithms, or certificates.
- It refuses writes to the default branch and checks all source files first.
- Fixed outdated status descriptions in the overlay.
- Moved old phase reports into `docs/history/` with a clear history label.
- Added an updated proof-task list and a certificate proof explanation.
- Kept the STE style target without claiming formal language compliance.

## Checks executed

- `python tests/run_independent_suite.py`: 12/12 passed.
- C++17 full replay: 10,323/10,323 passed.
- C++/Python comparison: 3,067/3,067 exact witnesses agreed.
- C++ certificate record audit: passed.
- Six safe text edit rules and corrupt-checkpoint tests: passed.

## Work that remains

1. Apply source corrections and build the original manuscript on a review
   branch. Connected GitHub branch creation previously returned HTTP 403.
2. Run the original repository's complete combined verification suite.
3. Finish a full formal audit of the universal run proof.
4. Prove a parameter-uniform upper-endpoint theorem, if possible.
5. Complete the originality comparison with full source papers.
6. Have each student independently validate and explain the mathematics.

The official ISEF rules require students to write their own submission
abstract, research plan, poster, and citations.
