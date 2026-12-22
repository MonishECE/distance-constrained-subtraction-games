# Regime Certificates (Supplementary)

**Status:** computer-assisted fixed-parameter proofs (`C`) using exact finite certificates plus the window/bridge lemmas B1 and B2.
**Main scope:** not required for Theorem A, B, or C.
**What it is not:** not a uniform symbolic theorem and not a proof that no other parameters work.

This page summarizes the certified finite-game intervals from the original Theorem C work.
It does not replace the original proof or scripts.

## 1. The template

For positive integers `k` and `A`, let `T(k, A)` be the statement

    start(n) is P in D(k, 1)  ⇔  n mod p ∈ R,

where

    p = 2k + A + 2,
    R = {0, A, k + A + 1}  (mod p).

Theorem B in the main package is the case `A = 86`, `k = 58..78`, with representative `k = 58`.

## 2. The twelve certified intervals

For odd `j ≥ 3`, define

    A_(j,0) = (2 + 5 · 2^j) / 3,
    A_(j,1) = (2 + 8 · 2^j) / 3,
    A_(j,2) = (2 + 11 · 2^j) / 3.

These are the three universal 1-run starts of group `j` in [RUN_HIERARCHY.md](RUN_HIERARCHY.md).

Certified intervals through `j = 13`:

| `j` | Family 0: `A` | `k` interval | Family 1: `A` | `k` interval |
|---:|---:|---|---:|---|
| 3 | 14 | `11`–`11` | 22 | `17`–`17` |
| 5 | 54 | `42`–`53` | 86 | `58`–`78` |
| 7 | 214 | `170`–`213` | 342 | `234`–`313` |
| 9 | 854 | `682`–`853` | 1366 | `938`–`1251` |
| 11 | 3414 | `2730`–`3413` | 5462 | `3754`–`5007` |
| 13 | 13654 | `10922`–`13653` | 21846 | `15018`–`20025` |

**Counts:**

| Range | Pairs |
|---|---:|
| `j ≤ 11` (ten intervals) | 2,583 |
| `j = 13` (two new intervals) | 7,740 |
| **Total (twelve intervals)** | **10,323** |

Contribution by interval for `j ≤ 11`:
`1 + 1 + 12 + 21 + 44 + 80 + 172 + 314 + 684 + 1254 = 2,583`.

The `j = 13` contribution is `2732 + 5008 = 7,740`.

## 3. Eight separate collapse certificates

Eight fixed-`k` certificates lie outside the 10,323 interval count:

| `(k, A)` | Full-state period | Window start `t` | Bridge end | Least start period |
|---|---:|---:|---:|---:|
| `(5, 6)` | 18 | 3 | 25 | 6 |
| `(7, 8)` | 24 | 15 | 45 | 8 |
| `(29, 30)` | 90 | 24 | 142 | 30 |
| `(117, 118)` | 354 | 0 | 470 | 118 |
| `(469, 470)` | 1410 | 0 | 1878 | 470 |
| `(1877, 1878)` | 5634 | 0 | 7510 | 1878 |
| `(7509, 7510)` | 22530 | 0 | 30038 | 7510 |
| `(30037, 30038)` | 90114 | 0 | 120150 | 30038 |

In each collapse case, `A = k + 1`, so

    p = 2k + A + 2 = 3A,   R = {0, A, 2A},

which is the same as "`A` divides `n`", with least starting period `A`.
The full-state certificate uses displacement `3A`; the least starting period is `A`.

The collapse cases are certified for the listed parameters.
"Collapse certified" does **not** assert that other `k` values fail or that no other genuine regime exists.

## 4. Additional `A = 14, k = 13` certificate

This certificate is outside the 10,323 count and separate from the eight collapses:

- Candidate template: `p = 2 · 13 + 14 + 2 = 42`, residues `{0, 14, 28}`.
- The original certifier searches for a 13-row window with displacement `42` and finds none.
- A bounded search finds an exact 13-row repetition with displacement **`210 = 5 × 42`** at `t = 0`.
- The start template holds through the inclusive bridge `0 + 13 + 210 − 1 = 222`.
- Event, interval, and direct Boolean solvers agree through the bridge.
- The window and bridge lemmas extend the template to every `n`.
- The arithmetic collapse gives least starting period `14`.

Evidence: `data/certificates/a14_fourth_loss_checks.json`, `notes/A14_FOURTH_LOSS.md`.

## 5. Boundary counterexamples

The adjacent failures (from the original manuscript, Table "First counterexamples at the regime boundaries"):

| `A` | `k_min − 1` | First failure `n` at `k_min − 1` | `k_max + 1` | First failure `n` at `k_max + 1` | Predicted / actual at `k_max + 1` |
|---:|---:|---:|---:|---:|---|
| 54 | 41 | 42 | 54 | 54 | P / N |
| 86 | 57 | 58 | 79 | 492 | P / N |
| 214 | 169 | 170 | 214 | 214 | P / N |
| 342 | 233 | 234 | 314 | 1314 | P / N |
| 854 | 681 | 682 | 854 | 854 | P / N |
| 1366 | 937 | 938 | 1252 | 5238 | P / N |
| 3414 | 2729 | 2730 | 3414 | 3414 | P / N |
| 5462 | 3753 | 3754 | 5008 | 20942 | P / N |
| 13654 | 10921 | 10922 | 13654 | 13654 | P / N |
| 21846 | 15017 | 15018 | 20026 | 83746 | P / N |

For `k_max + 1`, the template predicts P but the actual start is N in each listed case.
These failures show that each certified interval cannot be extended by one index on either side.
They do **not** show that no other parameter values are valid.

## 6. What is proved for each pair

For each fixed pair `(k, A)` in the twelve intervals:

1. Exact integer computation checks a repeated window of `k` consecutive rows (`Q_(t+i) = Q_(t+p+i)` for `i = 0, ..., k − 1`).
2. Exact computation checks the starting formula for all `n` through the inclusive bridge `t + k + p − 1`.
3. Lemmas B1 and B2 extend both facts to every `n ≥ 0`.

This is a valid proof for each fixed pair, assuming the exact computation is correct.
The original repository reports three independent solver implementations agreeing, and the independent C++ replay is recorded in `REPRODUCIBILITY.md`.

## 7. What is not proved

- **No uniform theorem.** There is no symbolic proof of the window, bridge, or template for arbitrary `k`.
- **No global exclusion.** The intervals are maximal contiguous intervals, not the complete set of valid parameters.
- **No upper endpoint formula.** The values `K_j` for `j ≥ 15` are not certified in the 10,323 count; see [ADVANCED_RESULTS.md](ADVANCED_RESULTS.md).
- **No template for arbitrary `A`.** The 10,323 fixed pairs do not prove the conjecture that only universal 1-run starts give genuine regimes.
- **No `m ≠ 1` claim.** All certificates use distance parameter `m = 1`.

## 8. Evidence and reproduction

| Evidence | Path |
|---|---|
| Certificates `j ≤ 11` | `data/certificates/regime_hierarchy_certificates.csv` |
| Certificates `j = 13` | `data/certificates/regime_hierarchy_j13.csv` |
| Summary `j ≤ 11` | `data/certificates/regime_hierarchy_summary.json` |
| Summary `j = 13` | `data/certificates/regime_hierarchy_j13_summary.json` |
| Collapse certificates | `data/certificates/collapse_checks.json` |
| `A = 14, k = 13` certificate | `data/certificates/a14_fourth_loss_checks.json` |
| Original theorem | `paper/theorems/theorem_C.tex` |
| J=13 evidence check | `python src/check_j13_evidence.py` |
| Evidence hashes | `python src/evidence_manifest.py --check` |

The complete independent C++ replay command is in [REPRODUCIBILITY.md](../../REPRODUCIBILITY.md).
This simplified package does not rerun that C++ replay.
