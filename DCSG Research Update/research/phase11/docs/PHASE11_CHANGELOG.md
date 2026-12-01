# Phase 11 change report

Date: November 22, 2026. This is a clean additive research supplement. The original GitHub repository is unchanged.

## New symbolic results

1. General second-loss bridge. If `A` is the first positive losing starting heap, every heap `A+1` through `A+k` is winning. Only one or two central first removals need a second winning reply at heap `A+k+1`.
2. Complete second positive loss `A+k+1` for family 0 and family 2, for every odd group `j>=3` and every move limit in the full Phase 10 first-loss interval.
3. Partial second-loss formula for family 1, in the explicit lower parameter subinterval for every odd `j>=5`.
4. A central empty full-state row band in family 0.
5. A diagonal full-state row formula `Q_(A+h)=[h-1,min(k,h+1)]` on the proved high strip of family 0.
6. Complete third positive loss `A+2k+2` in the full family-0 interval for every odd `j>=3`.
7. A general lower bound of `k+1` between consecutive losing starting heaps.
8. Small `A=22` symbolic results for `k=15` and `k=17`.

These are **symbolic proofs conditional on earlier proved project results**. No claim of publication priority is made.

## Independent verification

- Two independently structured solvers agree for 47 small move limits through heap 150.
- The complete finite first-two-loss checks cover 572 parameter values.
- Midpoint witnesses are checked for 9,108 parameter values and 13,662 critical pairs through `j=13`.
- Additional large-index witnesses cover indices through `j=201`.
- The third-loss audit checks 237 complete family-0 windows, including samples at `j=11`.
- It also checks 13,518 central empty rows, 26,561 diagonal rows, and 355 third-loss winning replies.
- Independent explicit-set third-loss crosschecks cover 16 small parameters.
- The fourth-loss table for `A=14`, `k=10..13`, is computed by both solvers and is **finite evidence only**.

Read `reports/verification.json` and `reports/third_family0_verification.json` for the exact data.

## Technical deliverables

- Two compiled mathematical PDFs and their LaTeX sources.
- High-school-level instructions and full ASD-STE100-inspired Markdown proofs.
- Executable verification code and independent negative controls.
- Small exact CSV tables, updated research log, checklist, and SHA-256 file manifest.

## What remains open

- A fourth-loss theorem valid in infinite parameter families.
- A full row-block induction and the three-residue periodic formula across infinite families.
- The general upper-endpoint law `K_j` and complete parameter regimes.
- Full family-1 second-loss behavior beyond the proved subinterval.
- The comprehensive prior-literature comparison.
- Execution of the original repository's combined tests and compiled integrated manuscript.
- Integration to a GitHub review branch (previous branch creation returned HTTP 403).

The existence of three correctly placed losing heaps does **not** prove the complete periodic template. Keep this warning in the manuscript.
