# Verification Report

**Date:** 22 December 2026
**Branch:** `education/theorem-a-first` (from `main` commit `326819c`)
**Environment:** Windows, Git Bash, Python 3.12.7, standard library only for the simplified checks.
**Commit:** the report is committed on `education/theorem-a-first`; see `git log` for the hash.

This report records what was actually run for the simplified package.
It separates symbolic proofs, computer-assisted proofs, computational evidence, and open claims.

## 1. Summary of commands and results

| Command | Exit status | Result |
|---|---:|---|
| `python simplified/verify_examples.py` | 0 | **PASS: 5804 checks passed.** Python 3.12.7, assertions enabled. Direct-solver rows agree with the interval formula on 2,820 `(k, m, n)` cases; the 16 example headings and displayed 43-bit sequence also match. |
| `python -O simplified/verify_examples.py` | 1 | **Expected failure.** `RuntimeError: Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE`. |
| `python simplified/benchmark_interval.py` | 0 | **PASS:** all 13 cases agree across three exact solvers; wrote `simplified/benchmarks/interval_benchmark.csv`. |
| `python simplified/make_figures.py` | 0 | **PASS:** 7 SVG files written. Separate XML parse: **7 files OK**. |
| `python src/verify_package.py` | 0 | **PASS:** solver self-tests, fast-solver crosschecks, manuscript synchronization, standalone structure, reproduced certificates, and paper tables. |
| `python -O src/verify_package.py` | 1 | **Expected failure.** `RuntimeError: Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE`. |
| `python src/check_j13_evidence.py` | 0 | **PASS:** 7,740 records; hash/coverage, fresh endpoints, boundaries, collapse, and late-window search. |
| `python src/evidence_manifest.py --check` | 0 | **PASS:** 35 preserved evidence files match `data/SHA256SUMS.txt`. |
| `python -m unittest discover -s tests -v` | 0 | **OK:** 26 tests ran in 223.607 s. |

**Baseline before edits (same branch, before any simplified changes):** `python -m unittest discover -s tests -v` → 26 tests OK in 226.788 s.

**Intentional non-zero exits:** the two optimized-mode (`-O`) commands must fail.
They are negative controls that prove assertions are guarded; they are not test failures.

**Not run in this simplified session:**

- the complete independent C++ replay of 10,323 interval certificates and eight collapses (described in `REPRODUCIBILITY.md`; the original repository audit records a fresh replay at its checkpoint);
- the full Phase 7–11 optional script suite beyond what `src/verify_package.py` runs;
- GitHub Actions (remote CI);
- any fair submission or external review.

## 2. What `simplified/verify_examples.py` checks

The verifier is independent of the original repository code.
It imports only the Python standard library and uses an assertion guard at load time.
It asserts listed numerical facts; it does not parse every number in the prose guides.

1. **Rules and small examples.** Legal removals, terminal states, and hand examples.
   It also checks `Q_0` full and starts `0` P, `1..k` N for `k = 1..8, m = 0..4`.
2. **Interval formula.** A direct set-based solver computes `A_n`, `Q_n`, and starts from the literal legal-move rule.
   The script compares the direct `Q_n` with the Theorem A formula applied to the direct-solver `A_n` on **2,820** `(k, m, n)` cases in two sweeps:
   - `k = 1..8, m = 0..3, n = 0..60`: 1,952 cases;
   - `k = 1..4, m = 0..6, n = 0..30`: 868 cases.
   For each non-full row it also checks that the entries are consecutive and that the row has at most `2m + 1` entries.
   This compares the formula with the direct solver; it is not a separate implementation of the recurrence and is not a proof of the general theorem.
3. **Periodicity examples.** Repeated windows and bridges for small games: `D(1, 0)`, `D(5, 1)`, `D(4, 1)`, and `D(2, 0)` (ranges `n ≤ 40` or smaller).
4. **Theorem B.** `k = 58` rows and starts through `n = 800`, the 58-row window at `t = 58`, displacement `204`, bridge through `319`, residues `{0, 86, 145}`, the least-start-period pattern and small-divisor window checks, and the boundary failures:
   - `k = 57, A = 86`: first failure `n = 58` (template predicts N, actual P);
   - `k = 79, A = 86`: first failure `n = 492` (template predicts P, actual N).
   The guide's modular argument proves the least starting period `204` and, for `k = 58`, the least eventual full-state period; the finite checks support these facts but do not replace the argument.
5. **`A = 54, k = 53`.** Rows and starts through `n = 400`, losing starts through `350`, full-state displacement `162` from `t = 0`, least starting period `54`, and no displacement-`54` window in the checked range `n ≤ 400`.
6. **Theorem C.** Base values `r(0..9)`, specific base rows `Q_1..Q_9`, `A_n` for `n = 5..15`, universal shape and recurrence through `n = 400` checked against a direct universal solver (where the finite cap is larger than the run), the compact and indexed values `r(0..42)`, the recurrence table for `t = 5..15`, both failures at `t = 4`, maximal 1-runs through `n = 170`, the finite restriction for `k = 30, n ≤ 30`, universal starts P only at `n = 0`, and the indicator-versus-start values.
7. **Document checks.** All 16 worked-example headings `EX-A1` ... `EX-C6` exist in `WORKED_EXAMPLES.md`, and the displayed 43-bit `r(0..42)` sequence in `THEOREM_C.md` matches the direct solver.
   The script does not verify every table cell or prose number in the Markdown files.

**Scope note:** the finite ranges (up to `n = 800` for Theorem B starts, `n = 400` for the universal sequence, `n = 170` for runs, and the 2,820-case sweep) are consistency and example checks.
The all-`n` claims rest on the symbolic proofs (A, C) or on symbolic lemmas plus finite certificates (B), not on these finite sweeps.

## 3. Benchmark results

Command: `python simplified/benchmark_interval.py` (median of 3 runs per case; exact deterministic counts).

All three exact solvers (`state_by_state`, `interval_solver`, `fast_interval_solver`) agreed on all **13** cases:
`m = 1` with `k ∈ {8, 16, 32, 64, 128}`, plus controls `m = 0` and `m = 2` with `k ∈ {8, 16, 32, 64}`, all with `N = 2000`.
The script writes the CSV and stops on any disagreement.

### Main table (`m = 1`)

| `k` | State checks | Interval checks | Check ratio | State ms | Interval ms | Time speedup | Event ms |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 78,211 | 15,972 | 4.90× | 13.997 | 3.306 | 4.23× | 1.848 |
| 16 | 286,405 | 31,880 | 8.98× | 48.188 | 4.962 | 9.71× | 1.802 |
| 32 | 956,151 | 63,504 | 15.06× | 159.573 | 10.367 | 15.39× | 1.985 |
| 64 | 3,864,477 | 125,984 | 30.67× | 635.680 | 16.833 | 37.76× | 1.991 |
| 128 | 13,852,855 | 247,872 | 55.89× | 2279.776 | 28.839 | 79.05× | 1.781 |

Controls at `k = 64`:
`m = 0`: check ratio `29.55×`, time speedup `40.51×`;
`m = 2`: check ratio `29.05×`, time speedup `38.19×`.

**Interpretation:**

- Candidate-check counts are exact for the stated `N = 2000` and do not depend on the machine.
  For `m = 1`, the interval recurrence uses `4.90×` to `55.89×` fewer candidate checks over the measured `k` range.
- Wall-clock speedups are machine-dependent.
  This run measured `4.23×` to `79.05×`; an earlier run on the same machine measured `4.72×` to `77.87×`.
  The table and figure were updated to the latest CSV.
- The event solver was faster still in these implementations.
- These results support a meaningful implementation-level improvement for this game.
  They do **not** prove asymptotic optimality, speedup in every language, or behavior for large `m`.

## 4. Figures

`python simplified/make_figures.py` generated seven SVG files:

- `figures/theorem_a_interval_intersection.svg`
- `figures/theorem_a_state_flow.svg`
- `figures/theorem_b_k58_strip.svg`
- `figures/universal_runs.svg`
- `figures/indicator_vs_starts.svg`
- `figures/proof_dependencies.svg`
- `figures/benchmark_interval.svg`

All seven were parsed with `xml.etree.ElementTree` and are valid XML.
The benchmark figure was regenerated after the benchmark CSV update.
The proof-dependency figure was regenerated after its layout edit.

**Visual review:** the figures were generated and XML-checked, but not inspected by a human designer in this session.
Students should view them before using them in a poster.

## 5. Mathematical audit checklist (request Section 5)

| Requirement | What was done | Result |
|---|---|---|
| 1. Verify every retained theorem against the original game definition | Read original `paper/main.tex`, `paper/theorems/theorem_A.tex`, `theorem_B.tex`, `theorem_C.tex`, and original scripts. Compared the simplified statements with the definitions. Compared direct-solver rows with the interval formula on 2,820 cases; checked the universal recurrence/shape and Theorem B examples against direct solvers. | **Pass.** No counterexample to A, B, or C found. |
| 2. Verify worked examples with an independent solver | `verify_examples.py` asserts key numerical facts for every worked-example section (16 headings), checks the headings, and checks the displayed 43-bit sequence in `THEOREM_C.md`; it does not parse every table cell or prose number. | **Pass** (5,804 total checks; stated scope only). |
| 3. Check recurrence base cases and parameter restrictions | Base values `r(0..9)` computed directly; induction base rows `Q_5..Q_9` checked; `t ≥ 5` used in Lemmas C4–C6; `t = 4` tested and both formulas fail; `n ≤ k` restriction checked; finite `k` / `m = 1` scope of B and C stated. | **Pass.** Threshold `t ≥ 5` is sharp. |
| 4. Check missing assumptions and circular reasoning | `PROOF_DEPENDENCIES.md` lists every dependency; induction hypothesis only on indices `< n`; Theorem B finite check is separate from the window/bridge lemmas; no proof assumes its conclusion. | **No circular step found.** |
| 5. Search small counterexamples and boundary cases | `D(3, 1)`, `n = 4` (full row with `A_n ≠ ∅`); `D(1, 0)` (eventual, not pure); `D(4, 1)` and `D(5, 1)` preperiods; `k = 57` at `n = 58`; `k = 79` at `n = 492`; `t = 4` failures; `k = 53`, `A = 54` period distinction; benchmark `m = 0, 2`; `D(5, 2)`, `s = 3` no legal moves. | **All behave as documented.** No counterexample to retained theorems. |
| 6. Separate symbolic proof, computer-assisted proof, and numerical evidence | Labels `S`, `C`, `O` used throughout `README`, theorem guides, `LIMITATIONS`, `EXCLUDED_MATERIAL`, supplementary pages. Theorem B called computer-assisted fixed-parameter proof. Benchmark called implementation evidence. | **Pass.** |
| 7. Review prior literature and identify genuinely original contributions | Read original `literature/ORIGINALITY_REVIEW.md`; confirmed RUTCOR 2012 index and archived Gurvich report (title, date, Section 9 rule and no-proof statement). Wrote `ORIGINALITY_REVIEW.md`; marked game and printed formulas as prior work; stated search is not exhaustive. | **Pass with stated limits.** |
| 8. Check whether simplifying Theorem C introduces errors | Compared recurrence, base values, and quantifiers with original Theorem C. Replaced the overused letter `m` by `t` for the half-index. Checked base cases, `Q_0`, `Q_4` exception, both parities, and the indicator-vs-start distinction. An independent audit caught a wrong displayed bit string and duplicate lemma in the draft; both were fixed and are recorded in Section 6.9. | **No error in the theorem; draft display/numbering errors corrected.** |

## 6. Mathematical errors and discrepancies found

### 6.1 Historical category error: row indicator vs starting outcome

`VERIFICATION_FINDINGS.md` reported that the template does not match the universal sequence because `r(1) = 1` while the template at `k = 1` predicts `1` is not P, and `r(0) = 1` while the template predicts `0` is P.

**Diagnosis:** category error.
`r(n)` is the **row indicator** (`1` when `Q_n ≠ ∅`), not a starting-position outcome.
The template `T(k, A)` describes **losing starts of the finite game `D(k, 1)`**, which are determined by `A_n = ∅`, not by `Q_n ≠ ∅`.
The base values `r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1` are correct for the row indicator.
No correction to Theorem C is needed; the mismatch is a definitions error in the historical note.

**Evidence:**

- Universal game: start `0` is P; every start `n ≥ 1` is N (remove all `n`).
  So the universal start sequence is `P, N, N, N, ...`, while `r(0) = 1` and `r(1) = 1`.
- In `D(58, 1)`, `r(6) = 1`, but start `6` is N (`6 mod 204 ∉ {0, 86, 145}`).
  In `D(5, 1)`, start `6` is P while `r(6) = 1` again.

### 6.2 `Q_n` full does not mean `A_n = ∅`

**Correct statement:** if `A_n = ∅`, then `Q_n` is full.
The converse is false.
Counterexample: `D(3, 1)`, `n = 4`: `A_4 = {2}` and `Q_4 = {1, 2, 3}`.

This is stated in Theorem A, EX-A3, and the practice questions, and is checked by the verifier.
No retained proof uses the false converse.

### 6.3 Overused notation `m` in original Theorem C

The original manuscript writes the recurrence for "every `m ≥ 5`" while `m` is also the game's distance parameter.
The simplified package uses `t` for the recurrence half-index:

    r(2t) = 1 − r(t),
    r(2t + 1) = 1 − max(r(t), r(t + 1))   for t ≥ 5.

The original statement is mathematically correct in context; the rename removes a student trap.

### 6.4 Base values and threshold

- Original and simplified agree: `r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1`.
- Both recurrence formulas fail at `t = 4`: direct computation gives `r(8) = 1` and `r(9) = 1`, while the formulas would give `0`.
- `Q_0 = [1, ∞)` in the universal game, unlike the finite-game `Q_0 = {1, ..., k}`. This is checked directly.

### 6.5 Endpoint law

- `notes/ENDPOINT_LAW_REVIEW.md` labels the proposed endpoint law a **conjecture**.
- The proposed deficit formula matches nine documented endpoint values `j = 7..23` (arithmetic check only).
- Endpoint certificates were later checked for `j = 25`; the interior after `j = 13` is open; `K_27` is an arithmetic prediction.
- The naive mapping `(k, A) ↦ (4k + 2, 4A − 2)` fails at `j = 11`: the naive image of `K = 5007` is `20030`, but `k = 20026` already fails at `n = 83746`.
- The missing step is a parameter-uniform transition-row induction.
- Membership at the upper boundary is not monotone in `k`; no binary-search argument is valid.
- **Classification:** open/conjecture, excluded from the main scope.

### 6.6 Silver and Gold endpoint claims

- **Silver:** the repository has parameter checks, local-row checks for `j = 7, 9, 11, 13`, and fixed endpoint probes for larger `j`.
  It does not have a uniform proof of the local-row lemma for all `j ≡ 3 (mod 6)`.
  The repository audit classifies uniform transition-row claims as computational support only.
  `FINAL_STATUS.md` also admits sufficiency on `[1, K_j]` is not verified for the Gold claim.
  **Classification:** unproved/overstated, not a theorem.
- **Gold:** `notes/GOLD_CLAIM_README.md` calls itself a complete proof, but the repository's later status says sufficiency on `[1, K_j]` is not verified, and the audit classifies the uniform claim as computational support only.
  **Classification:** unproved/overstated, not a theorem.

### 6.7 Rejected impact paper

The preserved file `notes/rejected/impact_paper.unsupported.tex.txt` has, among other problems:

- an incorrect legal-move example for `D(5, 2)`, `s = 3`: both `r = 1` and `r = 5` have distance `2`, so there are **no legal moves**;
- an overstated Theorem A;
- a claim that `j = 13` added over 10,000 pairs, when the actual count is `7,740`;
- unsupported adoption, citation, and application claims;
- invalid LaTeX.

**Classification:** rejected; preserved as a negative finding; not used.

### 6.8 Loss extensions, `m = 2`, and Theorem D

- Theorem D as a standalone theorem is redundant: `A = 214`, `k = 170..213` is already in the 10,323 certified pairs.
- First/second/third-loss theorems are symbolic and conditional on the earlier chain.
- Fourth-loss results are fixed-`k` (`A = 14`, `k = 10..13`); symbolic row identities remain open.
- `m = 2`: 14 scans reproduced; 8 fixed-`k` certificates; 6 computational-only cases; no general theorem.
- None of these is needed for the main scope.

### 6.9 Errors caught and fixed in this package's own drafts

- Removed a stray self-questioning sentence ("Wait: ...") from `PROOF_DEPENDENCIES.md`.
- Fixed the `THEOREM_A.md` benchmark table and control-run speedups after the benchmark rerun changed wall-clock times; regenerated the figure from the new CSV.
- Renamed free induction/index variables that clashed with the distance parameter `m` in `THEOREM_A.md` (`d`), `THEOREM_B.md` (`q`), and `supplementary/RUN_HIERARCHY.md` (`q`).
- Clarified the `k = 53`, `A = 54` wording: the known `t = 0` certificate uses displacement `162`; no displacement-`54` window occurs in the checked range `n ≤ 400`.
- Corrected the endpoint-law wording to match `notes/ENDPOINT_LAW_REVIEW.md`: the naive `(4k + 2, 4A − 2)` image of `K = 5007` is `20030`, but `k = 20026` fails at `n = 83746` (not an "endpoint value" comparison).
- Corrected the student study guide's explanation of the bridge start: starting outcomes are guaranteed to repeat by the row argument from `n = t + k` onward (not necessarily earlier).
- **Post-audit fixes (same day):**
  - Fixed the compact `r(0..42)` string in `THEOREM_C.md` (indices 22 and 27–29 were displayed wrong). Added a verifier check that the displayed string matches the direct solver.
  - Aligned all verifier descriptions with what the script actually does: two `(k, m, n)` sweeps totaling 2,820 cases, direct-solver comparison with the interval formula, example headings, and the displayed 43-bit sequence; removed claims that it parses all Markdown numbers or checks "anchor headings".
  - Removed the duplicate `Lemma C0`; the guide and figure now use lemmas C1–C6 consistently. Updated `make_figures.py`, regenerated `proof_dependencies.svg`, and fixed "five/four lemmas" wording in the study guide.
  - Fixed least-period wording: for `k = 58` both least starting period and least eventual full-state period are `204`; for `k = 59..78` only the least starting period is proved; for `k = 53`, `A = 54`, the package certifies displacement `162` and least starting period `54`, not that `162` is the least full-state period. Fixed `r(n + p)` to `Q_(n + p)` for rows.
  - Removed the out-of-scope "no finite subtraction set gives period 6" row from `LIMITATIONS.md`.
  - Corrected the dependency effect of removing A1: C1 is an independent proof of the same interval lemma, so the universal chain C1 → C4–C7 stands if C1 is kept.
  - Renamed the quotient variable in Lemma B2 (`a`) to avoid reusing `q` as the repetition index.
  - Made endpoint-evidence wording precise: endpoint probes for `j = 15, 17, 19, 21, 23` (not full intervals) and fixed-`k` certificates for both endpoints at `j = 25`.
  - Added the Gurvich `P_58` counterexample recorded in the repository literature review (`n = 419`) to the originality discussion.
  - Fixed prerequisites/induction-base wording in `MATHEMATICAL_FOUNDATIONS.md` and `THEOREM_C.md`; clarified the original verifier comparison wording in `THEOREM_A.md`.

## 7. Unsupported-claim scan

A search of the simplified documents for overclaim words (`first ever`, `guarantee`, `proved for all`, `complete proof`, `ready for`, `always faster`, `never fails`) found only:

- explicit negative statements (do not claim, not guaranteed, unproved/overstated);
- quotations of historical labels marked as wrong;
- correct statements that the bridge is guaranteed for all `n ≥ t + k` by the proved lemma;
- statements that the Theorem C proof is complete (symbolic).

No new unsupported mathematical claim was introduced.
Students must still write their own fair texts; this package does not supply them.

## 8. Remaining proof gaps and assumptions

| Gap or assumption | Status |
|---|---|
| Parameter-uniform finite-game template for arbitrary `k, A` | Open; fixed pairs certified |
| Proof that the certified intervals are the only valid parameters | Not proved; adjacent failures only establish maximal contiguous intervals |
| Closed form and proof of upper endpoints `K_j` / deficits `d_j` | Conjecture; missing uniform transition-row induction |
| Silver claim uniform local-row lemma | Not proved; finite checks only |
| Gold claim sufficiency on `[1, K_j]` | Not proved |
| Genuine/non-genuine triples conjecture | Open |
| General `m = 2` theorem (and `m ≥ 3`) | Open |
| Uniform first/second/third/fourth-loss results | Conditional or fixed-`k` only |
| Exhaustive literature originality | Not done; limited search |
| Correctness of Python verification code | Trust assumption; mitigated by symbolic proofs, independent solvers, and exact arithmetic; not formalized in a proof assistant |
| C++ replay in this simplified session | Not rerun here; recorded in original audit |

**Important:** none of these gaps is used as a premise for Theorem A, Theorem B, or Theorem C.
Removing the excluded and supplementary material leaves the three retained results and their proofs intact.

## 9. Files touched and preservation check

- **Added:** everything under `simplified/` (see [CHANGELOG.md](CHANGELOG.md) for the complete list).
- **Modified:** root `README.md` (simplified-package section and contents row) and root `AI_USE.md` (22 December 2026 disclosure and inventory rows).
- **Preserved:** all original proofs, manuscripts, certificates, datasets, source code, tests, audits, and notes.
  The branch diff against `main` contains only the two root modifications and the new `simplified/` directory.
- **Branch:** `education/theorem-a-first`.
  `main` was not modified; no merge was made; no push was performed.

## 10. Conclusion

- **Retained results:** all pass their checks and no counterexample was found.
- **Failed checks:** none, except the two intentional optimized-mode rejections.
- **Open or unproved claims:** clearly classified as `C`-fixed-parameter, conditional, computational-only, or `O`; none is presented as a proved theorem.
- **Student readiness:** the retained material is self-contained and feasible in about 34–45 focused hours per student; fair advancement is not guaranteed.
