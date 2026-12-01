# Distance-Constrained Subtraction Games — Research Additions (Phases 7–11)

This directory contains **unmerged research supplements** prepared for review. It does not replace the original `paper/`, `overleaf/`, `src/`, or `data/certificates/` directories.

## Read in order

1. `phase07/README.md`: Consolidated mathematical and reproducibility review.
2. `phase08/README.md`: First-restricted-heap theorem and large boundary probes.
3. `phase09/README.md`: Zero-run obstruction and parameter-exclusion counting.
4. `phase10/README.md`: Uniform first positive losing heap theorem.
5. `phase11/README.md`: Second- and third-loss theorems and the next open problem.

## Proof status — important

- **Reviewed symbolic arguments:** Read the exact proof and its prerequisites. Independent author review and a complete originality review are still required.
- **Computer-assisted finite certificates:** Valid only for the exact parameters and verification method stated. Finite evidence alone does not prove a uniform theorem.
- **Open:** Full positive periodicity across all group indices, complete upper-endpoint formula, fourth positive losing heap, and comprehensive comparison with prior literature.
- The original integrated manuscript and native combined test suite **have not been validated as part of this publication bundle**.

## How to verify

Start with each phase README. Run its individual tests from that phase's directory. Do not assume that scripts can be run from the repository root.

```powershell
cd research/phase11
python tests/test_second_loss.py
python tests/test_third_family0.py
```

This package preserves original file paths relative to each supplement. Before changing the canonical paper, compare the theorem hypotheses and run the original repository's full suite.

## Editorial rule

Use ASD-STE100-inspired clear English. Separate: **proved**, **computer-assisted**, **observed**, and **open**. Credit previous research accurately. Student authors must independently check and understand the work.

## Publication status

This package does **not** mean that GitHub has received the research additions. The supplied PowerShell script is an optional manual publication route. It pushes to a *new branch*; it does not merge to `main`.
