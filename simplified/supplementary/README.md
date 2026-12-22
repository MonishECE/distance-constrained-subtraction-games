# Supplementary Material

This folder keeps the advanced proved results and fixed-parameter certificates from the original Theorem C work.
They are **preserved and explained**, but they are **not required** for the three main simplified results (Theorem A, Theorem B, Theorem C).

Original research files were not moved or edited.
These pages summarize them and point to the originals.

## 1. Contents

| File | Topic | Evidence type | Needed for main results? |
|---|---|---|---|
| [RUN_HIERARCHY.md](RUN_HIERARCHY.md) | Exact formulas for all maximal runs of the universal indicator `r(n)` | Symbolic proof (`S`), downstream of Theorem C | No |
| [REGIME_CERTIFICATES.md](REGIME_CERTIFICATES.md) | 12 certified finite-game intervals (10,323 pairs), 8 separate collapse certificates, additional `A = 14, k = 13` certificate | Exact finite certificates + window/bridge induction (`C`) | No |
| [ADVANCED_RESULTS.md](ADVANCED_RESULTS.md) | Immediate upper bound, arithmetic collapse, lower-boundary mechanism, upper-boundary open problem, genuine/non-genuine conjecture | `S` for the first three; `O` for the open parts | No |

Excluded items (first through fourth losses, `m = 2`, endpoint claims, rejected impact paper) are listed in [../EXCLUDED_MATERIAL.md](../EXCLUDED_MATERIAL.md).

## 2. Key numbers

### Certified intervals

There are **12** contiguous parameter intervals in the regime hierarchy through `j = 13`:

- **2,583** fixed pairs through `j = 11` (`src/verify_hierarchy.py`);
- **7,740** fixed pairs at `j = 13` (`src/verify_j13.py`);
- total **10,323** fixed pairs.

Each pair is certified for all `n` by an exact repeated-row window and a complete starting bridge, using Lemmas B1 and B2.

### Separate certificates outside the 10,323 count

- **8** collapse-only certificates: `(k, A) = (5, 6), (7, 8), (29, 30), (117, 118), (469, 470), (1877, 1878), (7509, 7510), (30037, 30038)`.
- **1** additional `A = 14, k = 13` certificate with full-state displacement `210` and least starting period `14`.

### What the certificates do not prove

- They do **not** prove a uniform formula for arbitrary `k`.
- They do **not** exclude other valid parameters outside the listed intervals; adjacent failures only show that each listed interval is maximal as a contiguous interval.
- They do **not** prove the upper endpoint formula or the genuine/non-genuine conjecture.
- They do **not** prove any statement about `m = 2` or about the endpoint law.

## 3. Evidence files in the original repository

| Evidence | Path |
|---|---|
| 2,583 certificates through `j = 11` | `data/certificates/regime_hierarchy_certificates.csv` |
| 7,740 certificates at `j = 13` | `data/certificates/regime_hierarchy_j13.csv` |
| Summary through `j = 11` | `data/certificates/regime_hierarchy_summary.json` |
| Summary at `j = 13` | `data/certificates/regime_hierarchy_j13_summary.json` |
| Eight collapse certificates | `data/certificates/collapse_checks.json` |
| `A = 14, k = 13` additional certificate | `data/certificates/a14_fourth_loss_checks.json` |
| Original Theorem C source | `paper/theorems/theorem_C.tex` |
| Repository audit classification | `audit/REPOSITORY_AUDIT_2026_12.md`, `audit/TECHNICAL_APPENDIX.md` |

## 4. Reproduce the checks

From the repository root:

```sh
python src/verify_package.py
python src/check_j13_evidence.py
python src/evidence_manifest.py --check
```

The complete independent C++ replay of all 10,323 interval certificates and eight collapses is described in [REPRODUCIBILITY.md](../../REPRODUCIBILITY.md).
The simplified package did not rerun that C++ replay; the original repository audit records a fresh replay at its checkpoint.

## 5. Why this material is supplementary

The main simplified scope is:

- **Theorem A:** exact row intervals, finite memory, eventual periodicity (symbolic).
- **Theorem B:** one representative computer-assisted family, `k = 58`, inside the 21 values `k = 58..78` (symbolic lemmas + finite certificates).
- **Theorem C:** universal row shape and even-odd recurrence for `t ≥ 5` (symbolic).

The run hierarchy uses Theorem C and adds many formulas; the 10,323 certificates add large finite tables; the boundary results depend on the hierarchy and leave an open uniform proof.
None of them is needed to understand or defend A, B, or C.
They are kept here so that the work is preserved and students can go deeper after mastering the core.
