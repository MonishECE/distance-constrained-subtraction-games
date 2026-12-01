# Phase 10 change log — November 22, 2026

## New mathematical statements

1. **Uniform first-loss theorem:** A universal run of ones that ends at a zero gives a computable interval of move limits. The first positive losing starting heap is exactly twice the zero's index. Proof is symbolic and does not rely on any finite-parameter certificate.
2. **Three infinite positive families:** The established universal run hierarchy gives explicit `A`, `k_min`, and `k_max` formulas for three families for all eligible odd group indices `j`. The exceptional `j=3` second family is handled separately.
3. **Sharp adjacent lower-boundary result:** The initial heap `A` becomes winning at `k_min-1` for the main interval families, with an explicit winning removal.
4. **Near-cap rows:** Exact full-state rows at `k+2` and `k+3` and exact starting outcomes at `k+2` through `k+5`, for `k>=13`.

## Improved precision

- A **first-loss theorem** does not imply the **three-residue periodic template**. The test at `k=79, A=86, n=492` gives an explicit counterexample.
- The Phase 9 necessary exclusions remain correct and are not replaced by the Phase 10 positive statements.
- Theorem originality is **not established**. A completed source comparison is required.
- The full original repository and its integrated paper have not been updated by this overlay.

## New verification materials

- Two independent implementations: direct set-based recurrence and event-based interval recurrence.
- Exhaustive short intervals and sharp boundary tests.
- High-group sampled tests through `j=17`; exact integer group algebra through `j=201`.
- Exact early-heap outcomes and rows for nearly 3,000 `k` values.
- Standalone LaTeX and a compiled PDF.

## Scope of source modifications

This overlay adds research files only. It does not delete, rename, or rewrite any prior proof or certificate. The original GitHub `main` branch remains unchanged. Read the integration plan before committing anything.
