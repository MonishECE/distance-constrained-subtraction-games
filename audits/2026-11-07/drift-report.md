# EGM reproducibility drift review

Scope: the active repository README files, reproducibility instructions, and
affine-analysis guide, compared with their referenced verification and generation
code. Historical audits and generated analysis reports were supporting context,
not new specifications. This is a focused source/document review, not a new
mathematical peer review or a full rerun of every research experiment.

## README.md

- Fixed: the combined verification entry point omitted the fast interval solver's
  independent cross-checks and the existing main/C manuscript synchronization
  check. Both now run in its temporary workspace. Its documented scope now
  explicitly excludes the separate hierarchy and j=13 checks.

## REPRODUCIBILITY.md

- Fixed: requiring assertions was documented but not enforced. The `assert
  __debug__` guards were themselves erased by optimization. Eight verification
  entry points now reject optimized execution at module import using ordinary
  conditional exceptions, before computation or artifact writes. The manuscript
  synchronization check also now raises explicitly on a mismatch under `-O`.
- Fixed: raw JSON byte comparison made reproduction depend on platform newline
  conventions, an issue already identified in the October audit. JSON is now
  compared by parsed values; CSV bytes and embedded evidence hashes remain exact.
- Follow-up: the resumable j=13 writer flushes individual JSONL records, but
  `src/verify_j13.py:load_done` parses every nonempty line without recovery.
  An interruption leaving a partial last record would prevent resumption.
  Add recovery limited to an incomplete final record, while rejecting malformed
  interior records and validating checkpoint records before reusing them.

## methodology/README.md

- Fixed: the README attributed the interval recurrence and naive P/N solver to
  `src/full_state_analysis.py`. The A/B methodology script defines those solvers
  independently; C imports them from A/B. The documentation now reflects the
  actual independence boundary.

## paper/README.md

- Fixed: removed duplicated compilation instructions.

## overleaf/README.md

No drift detected in the standalone-source instructions. LaTeX compilation was
not performed in this review.

## AFFINE_ANALYSIS_GUIDE.md

No drift detected in the inspected extractor workflow and stated distinction
between finite reconstruction and symbolic proof. The full affine batch was not
regenerated in this review.

## Remaining verification coverage

- `src/sync_manuscripts.py` only generates/checks main and Theorem C. Extending it
  to A/B would prevent those standalone copies diverging after canonical edits.
- The long hierarchy rebuild and checks through ten million heaps remain separate
  manual commands. This pass does not claim fresh verification of every parameter.

## Validation of this pass

- WSL Ubuntu, Python 3.14.4: `python3 src/verify_package.py` passed, including
  regenerated A/B/C artifacts, paper tables, fast-solver cross-checks, and main/C
  synchronization.
- `python3 src/check_j13_evidence.py` passed: 7,740 published records, hash and
  coverage, fresh endpoints, boundary counterexamples, collapse, and window-search
  regressions. Interior certificates were not all freshly recomputed.
- `python3 -m unittest discover -s tests -v` passed both tests: 48 subprocess
  cases cover eight verifier modules, three optimization modes, and execution
  versus import; a separate test checks clean and deliberately altered manuscripts.
- `git -c core.whitespace=cr-at-eol diff --check` passed. The override recognizes
  existing CRLF source files without changing their line-ending convention.
- Published certificate files and theorem sources were not modified.
