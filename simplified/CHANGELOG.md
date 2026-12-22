# Simplified Package Changelog

**Branch:** `education/theorem-a-first`
**Base commit:** `326819c` (the `main` commit at branch creation)
**Date:** 22 December 2026

All changes for the simplified research package are on this branch.
`main` was not modified, and no merge or push was done by this session.

## Added: simplified research package (`simplified/`)

### Core student documents

- `simplified/README.md` — overview, retained results, reading order, file list, quick verification, evidence labels, exclusions, originality summary, fair-preparation rules.
- `simplified/THEOREM_A.md` — centerpiece theorem: rules, intuition, exact interval formula, finite memory, pigeonhole periodicity, diagrams, rigorous proof, example, significance, benchmark, limitations, practice.
- `simplified/THEOREM_B.md` — supporting application: `k = 58` representative of the 21 values `k = 58..78`; window and bridge lemmas; least starting period; full-state vs starting-position period; boundaries; limitations.
- `simplified/THEOREM_C.md` — universal row theorem and even-odd recurrence for `t ≥ 5`; base values `r(0..9)`; lemmas C1–C6; sharp failure at `t = 4`; indicator-vs-start distinction; proof; limitations; practice.
- `simplified/MATHEMATICAL_FOUNDATIONS.md` — sets, intervals, induction, pigeonhole, residues, P/N positions, row definitions, check questions.
- `simplified/WORKED_EXAMPLES.md` — verified examples `EX-A1` to `EX-C6`; exact values for A, B, C; boundary cases; start-vs-indicator table.
- `simplified/STUDENT_STUDY_GUIDE.md` — 34–45 hour module plan, team roles, checkpoints, coding exercises, common mistakes, fair rules, estimated difficulty.
- `simplified/PRACTICE_QUESTIONS.md` — questions with worked answers for A, B, C, proofs/evidence, and oral fair preparation.
- `simplified/PROOF_DEPENDENCIES.md` — dependency table, circularity and missing-assumption audit, non-dependencies, what breaks if a dependency is removed.
- `simplified/ORIGINALITY_REVIEW.md` — direct Gurvich 2012 overlap, related literature table, OEIS checks, claim-by-claim originality assessment, safe fair wording.
- `simplified/LIMITATIONS.md` — theorem limits, open problems, historical claim statuses, verification/benchmark limits, readiness estimate.
- `simplified/VERIFICATION_REPORT.md` — commands run, actual outputs, mathematical audit checklist, errors found/corrected, evidence classes, remaining gaps.
- `simplified/CHANGELOG.md` — this file.

### Exclusion and supplementary records

- `simplified/EXCLUDED_MATERIAL.md` — preserved-but-excluded material with honest status: Theorem D standalone, first/second/third/fourth losses, `m = 2`, Silver claim, Gold claim, uniform endpoint laws, exploratory simulations, rejected impact paper.
- `simplified/supplementary/README.md` — scope and key counts of supplementary material.
- `simplified/supplementary/RUN_HIERARCHY.md` — exact formulas and proof idea for all maximal runs of the universal indicator.
- `simplified/supplementary/REGIME_CERTIFICATES.md` — 12 certified intervals (10,323 pairs), 8 separate collapse certificates, additional `A = 14, k = 13` certificate, boundary failures, what is not proved.
- `simplified/supplementary/ADVANCED_RESULTS.md` — immediate upper bound, arithmetic collapse, lower-boundary proof, upper-boundary observations, endpoint-law conjecture and failed naive mapping, genuine/non-genuine triples conjecture.

### Scripts, benchmark, and figures

- `simplified/verify_examples.py` — independent set-based verifier with its own direct legal-move solver; compares direct rows with the Theorem A interval formula on 2,820 cases, checks key worked-example values, universal shape/recurrence through `n = 400`, boundary cases, the 16 `EX-` headings, and the displayed 43-bit `r(0..42)` sequence. Rejects optimized Python mode (`-O`/`-OO`).
- `simplified/benchmark_interval.py` — reproducible benchmark of state-by-state, interval, and event-driven exact solvers over 13 cases (`m = 0, 1, 2`); writes CSV and stops on any solver disagreement.
- `simplified/benchmarks/interval_benchmark.csv` — generated benchmark output.
- `simplified/make_figures.py` — generates seven SVG figures from exact data and the benchmark CSV; no external packages.
- `simplified/figures/*.svg` — seven generated diagrams:
  - `theorem_a_interval_intersection.svg`
  - `theorem_a_state_flow.svg`
  - `theorem_b_k58_strip.svg`
  - `universal_runs.svg`
  - `indicator_vs_starts.svg`
  - `proof_dependencies.svg`
  - `benchmark_interval.svg`

## Modified: root files

- `README.md` — added a "Simplified research package" section near the top linking to `simplified/README.md`, the supplementary folder, and the exclusion record; added a `simplified/` row to the repository-contents table. All original research links and content preserved. States that original files are unchanged and `main` is untouched.
- `AI_USE.md` — added the 22 December 2026 Freebuff (Buffy) disclosure section and two rows to the artifact inventory. The earlier 10–11 December 2026 record is preserved. No fair abstract, poster, research plan, or submission citations were written.

## Mathematical corrections, clarifications, and classifications

- **Row indicator vs starting outcome:** corrected the historical confusion in `VERIFICATION_FINDINGS.md`. `r(n) = 1` means `Q_n` is nonempty, not that start `n` is P. In the universal game the start is P only at `n = 0`; in `D(58, 1)` the losing starts are residues `{0, 86, 145}` modulo `204`.
- **Full row vs empty `A_n`:** stated and used only the correct implication: `A_n = ∅` implies `Q_n` is full. The converse is false (`D(3, 1)`, `n = 4`: `A_4 = {2}`, `Q_4 = {1, 2, 3}`).
- **Recurrence threshold and base cases:** Theorem C recurrence is stated and checked for `t ≥ 5`, with base values `r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1`. Both formulas fail at `t = 4`; this sharpness is checked by the verifier and explained in `THEOREM_C.md` and `WORKED_EXAMPLES.md`.
- **Notation:** original Theorem C uses `m` for both the distance parameter and the recurrence half-index. The simplified package uses `t` for the half-index: `r(2t) = 1 − r(t)`, `r(2t + 1) = 1 − max(r(t), r(t + 1))`.
- **Q_0 special case:** Theorem C treats `Q_0 = [1, ∞)` separately; `A_0 = ∅` makes the universal row infinite, unlike the finite-game `Q_0 = {1, ..., k}`.
- **Starting period vs full-state period:** illustrated by `A = 54, k = 53`: least starting period `54`, certified full-state displacement `162 = 3 × 54` (the package does not prove that `162` is the least full-state period there). For Theorem B `k = 58`, both the least starting period and the least eventual full-state period are proved to be `204` by the shift-orbit argument. For the other 20 values `k = 59..78`, only the least starting period `2k + 88` is proved.
- **Boundary checks:** `k = 57, A = 86` fails at `n = 58` (template predicts N, actual P); `k = 79, A = 86` fails at `n = 492` (template predicts P, actual N). Verified independently.
- **Endpoint law:** classified as **conjecture**, following `notes/ENDPOINT_LAW_REVIEW.md`. Nine documented endpoints `j = 7..23` match the proposed formula; endpoint certificates exist through `j = 25`; interior and uniform proof remain open. The naive mapping `(k, A) ↦ (4k + 2, 4A − 2)` fails at `j = 11` (naive image `20030`; `k = 20026` fails at `n = 83746`). Do not use binary search: membership is not monotone.
- **Silver claim:** classified as **unproved/overstated**, not a theorem. Evidence is local-row checks for `j = 7, 9, 11, 13` and fixed endpoint probes; there is no uniform proof of the local-row lemma for all `j ≡ 3 (mod 6)`. The historical `VERIFIED AND READY FOR ISEF` label is recorded as a research-integrity issue.
- **Gold claim:** classified as **unproved/overstated**. `FINAL_STATUS.md` itself says sufficiency on `[1, K_j]` is not verified; `notes/GOLD_CLAIM_README.md` overstates the evidence.
- **Rejected impact paper:** preserved but excluded. Its legal-move example for `D(5, 2)`, `s = 3` is wrong: both `r = 1` and `r = 5` have distance `2`, so there are no legal moves. It also overstates `j = 13` added pairs (actual `7,740`).
- **Theorem D:** not retained as a standalone theorem; its `A = 214`, `k = 170..213` family is inside the 10,323 certified pairs.
- **Losses and `m = 2`:** classified as conditional, fixed-parameter, or bounded computational; not uniform theorems. First/second/third losses are conditional on the earlier chain; fourth loss is fixed-`k` (`k = 10..13`); `m = 2` has 14 scans, 8 fixed-`k` certificates, and 6 computational-only cases.

## Benchmark and figures update

- Reran `benchmark_interval.py` on 22 December 2026; all 13 cases agreed across the three exact solvers.
- Updated the `m = 1` table in `THEOREM_A.md` and the control-run speedups to the latest CSV times (the previous draft quoted an earlier run). Count ratios are unchanged and deterministic; wall-clock times vary.
- Regenerated all seven SVG figures after the benchmark and proof-dependency layout changes; all parsed as valid XML.

## Verification summary

Recorded in full in [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md):

- `python simplified/verify_examples.py` — PASS, 5,804 checks (after post-audit document checks).
- `python -O simplified/verify_examples.py` — expected nonzero rejection.
- `python simplified/benchmark_interval.py` — PASS, 13 cases agree.
- `python simplified/make_figures.py` — PASS, 7 SVG files, valid XML.
- `python src/verify_package.py` — PASS.
- `python -O src/verify_package.py` — expected nonzero rejection.
- `python src/check_j13_evidence.py` — PASS (7,740 records).
- `python src/evidence_manifest.py --check` — PASS (35 files).
- `python -m unittest discover -s tests -v` — PASS: 26 tests OK in 223.607 s.

## Post-audit corrections

An independent audit was run after commit `6600f14`; the retained proofs and certificates passed its checks. The assistant fixed these documentation and consistency defects:

- Corrected the compact `r(0..42)` string in `THEOREM_C.md` and added a direct-solver check of the displayed sequence.
- Removed the duplicate `Lemma C0`; lemmas are C1–C6 everywhere. Updated the study guide wording and relabeled the proof-dependency figure into boxes C1–C6, C5/C6, then Theorem C; regenerated the SVG.
- Aligned `README.md`, `VERIFICATION_REPORT.md`, `WORKED_EXAMPLES.md`, `LIMITATIONS.md`, and this changelog with what `verify_examples.py` actually checks (two sweeps totaling 2,820 cases; direct-solver comparison with the formula; key values, headings, and one sequence; not a Markdown parser).
- Corrected least-period statements: least full-state period is proved only for `k = 58`; general `k = 58..78` proves least starting period; `k = 53` certifies displacement `162`, not least full-state period. Fixed the rows-vs-indicator symbol in the Theorem A limitation.
- Removed the out-of-scope "period 6" open-problem row.
- Corrected the A1 dependency effect (C1 is independent of A1).
- Renamed the quotient variable in Lemma B2 to `a`.
- Made endpoint-probe wording precise; added the Gurvich `P_58` counterexample (`n = 419`) to the originality review.
- Updated prerequisites, induction-base wording, and the original-verifier comparison description.
- Recorded the audit fix in `AI_USE.md`.

All checks were rerun after these edits: `verify_examples.py` passed 5,804 checks, `-O` rejected as expected, all seven SVGs regenerated and parsed, and links resolve.

## Not changed

- `main` branch (still at `326819c` at branch creation; no commits or merges by this session).
- All original research files, proofs, manuscripts, certificates, datasets, source code, tests, audits, and notes.
- No original file was deleted.
- No license, citation, official abstract, poster, research plan, or submission material was added.
- No push was performed.
