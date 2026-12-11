# Machine-generated technical verification appendix

**Audience:** reviewers and students checking evidence.
**Status:** machine-generated verification aid, not a student-authored manuscript, abstract, poster, or research plan. Values must be regenerated before later use.

## Evidence classes

| Class | Meaning |
|---|---|
| 1 | Complete symbolic proof |
| 2 | Exact finite certificate plus a valid general induction |
| 3 | Computational support only |
| 4 | No adequate supporting evidence |

| Claim | Class | Evidence |
|---|---:|---|
| Theorem A interval formula and eventual periodicity | 1 | `paper/theorems/theorem_A.tex` |
| Theorem B, 21 fixed parameters | 2 | `methodology/theorem_B/verify_theorems_ab.py` |
| Universal row recurrence and run hierarchy | 1 | `paper/theorems/theorem_C.tex` |
| Twelve listed hierarchy intervals, 10,323 pairs | 2 | Fresh C++17 replay and both CSV files |
| Eight separate collapse certificates | 2 | `data/certificates/collapse_checks.json` and extended C++ replay |
| Additional A=14,k=13 collapse | 2 | `data/certificates/a14_fourth_loss_checks.json` |
| Phase 10 first-loss theorem | 1, conditional on Theorem C | Phase 10 proof with small-child clarification |
| Phase 11 second/third-loss theorems | 1, conditional on earlier results | Phase 11 proofs and independent mathematical review |
| A=22 seven-entry second-loss table | 3, except symbolic k=15,17 arguments | Phase 11 `verification.json` |
| A=14 fourth losses at k=10,12 | 2, finite rows plus spacing reduction | `notes/A14_FOURTH_LOSS.md` |
| Eight m=2 fixed-k certificates | 2 | `data/certificates/m2_small_checks.json` |
| Six other m=2 scans under the bounded search | 3 | Same report |
| Uniform endpoint law and uniform regime hierarchy | 3 | `notes/ENDPOINT_LAW_REVIEW.md` |
| Any universal m=2 formula | 4 | No adequate general evidence |

## Twelve interval families

| j | A, family 0 | k interval | A, family 1 | k interval |
|---:|---:|---|---:|---|
| 3 | 14 | 11–11 | 22 | 17–17 |
| 5 | 54 | 42–53 | 86 | 58–78 |
| 7 | 214 | 170–213 | 342 | 234–313 |
| 9 | 854 | 682–853 | 1366 | 938–1251 |
| 11 | 3414 | 2730–3413 | 5462 | 3754–5007 |
| 13 | 13654 | 10922–13653 | 21846 | 15018–20025 |

The interval total is 2,583 through j=11 and 7,740 at j=13, or 10,323. The eight separate collapses and the new A=14,k=13 certificate are outside this count.

## Actual validation at this checkpoint

- Root unit discovery: 26 test methods, including independent solvers, hand examples, corruption, optimized-mode, checkpoint, and stored-replay controls.
- Combined package verifier: PASS under normal Python; intentional nonzero rejection under `python -O`.
- Fresh C++17 hierarchy replay: all 10,323 interval cases and eight separate collapses.
- Phase 10/11 tests: PASS. Phase 7 endpoint arithmetic and six-group side-by-side boundary checks: PASS.
- Tectonic 0.15.0: 19 active standalone documents compiled; one rejected impact document failed and was quarantined.

Exact commands and limitations are in `REPRODUCIBILITY.md`. GitHub CI status is separate and must not be inferred from these local results.
