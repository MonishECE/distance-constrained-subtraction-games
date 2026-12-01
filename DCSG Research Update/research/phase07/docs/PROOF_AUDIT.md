# Source-based mathematical audit — 2026-11-19

Scope: `MonishECE/distance-constrained-subtraction-games` on `main`, inspected through connected GitHub. This is a review aid, not an edited authoritative proof.

## Results inspected

| Source | Finding | Next verification |
| --- | --- | --- |
| `paper/theorems/theorem_A.tex` | Interval characterization and finite-state eventual periodicity have self-contained arguments. | Cross-check normal-play convention and terminal row against independently computed examples. |
| `paper/theorems/theorem_B.tex` | Provides exact parameter list, window offsets `t`, bridge formula, and minimal-period argument. | Independent `tests/independent_b_audit.py` reran all 21 finite window and bridge obligations: PASS. |
| `paper/theorems/theorem_C.tex` | Includes symbolic universal recursion/run hierarchy, finite regime certificates, a lower-boundary obstruction, and explicitly open upper-endpoint conjectures. | Full formal proof review of doubling/run hierarchy and a symbolic upper-boundary derivation remain outstanding. A fresh C++17 run has now independently certified all 7,740 j=13 parameter pairs. |
| `REPRODUCIBILITY.md` | Distinguishes fast evidence audit, long full j=13 recertification, and large-scale scans. | The source scripts in the original repository still need their own combined test run and original main-paper build. The new C++ and Python tools are independent supplementary checks. |
| `notes/current_findings.tex` | A Nov 7 note proposes residue-dependent closed form for upper deficits as a conjecture. | Reconcile this exploratory proposal with `theorem_C.tex` stating no *proved* upper-endpoint formula. Do not upgrade conjecture. |
| `paper/README.md` | Contains an identical LaTeX compilation paragraph twice. | Delete duplication in a reviewable source edit after branch access. |

## Precise evidence-status language

- Theorem A: elementary symbolic proof, independently reviewed at the level of its displayed argument.
- Theorem B: 21 **computer-assisted fixed-parameter** proofs, each using a checked finite repeated-state window plus exact induction. Independent Python suite reran finite obligations and direct cross-checks; not a parameter-uniform proof.
- Theorem C universal recursion and run hierarchy: claimed symbolic results in existing source; full line-by-line formal audit not complete.
- Theorem C twelve parameter intervals (10,323 pairs): all exact repeated-state windows and starting bridges were independently recalculated by the C++17 verifier. A separate Python verifier matched 3,067 witnesses exactly. The parameter-uniform theorem remains open.
- Endpoint deficit formula: conjecture in current findings, not a theorem.
- Explicit counterexamples `k=57,n=58` and `k=79,n=492` independently reproduced for the A=86 template.

## Proof obligations to pursue

1. Formalize the exact definition of the first move separately from states `(n,s)`.
2. Independently verify the universal-game recursion at small n and then its doubling-run induction.
3. Reproduce the original `verify_package.py` without optimization flags (`-O` disables assertions) and record hashes.
4. Audit `check_j13_evidence.py` to determine whether the supplied hashes independently certify data integrity or rely on precomputed trusted files.
5. COMPLETED: independently certify all 10,323 finite parameter pairs with a C++17 solver; cross-check 3,067 of its exact witnesses against the Python solver. Keep this result separate from the original repository combined suite.
6. Investigate transition from `k=K_j` to `k=K_j+1` by parameterized state-row inequalities rather than unsupported monotonicity.
7. Formulate upper endpoint claim as falsifiable conjecture including exact domain and mod-6 cases.

## Risks and scope

The mathematical status of results is not equivalent to originality relative to the literature. Subtraction games have extensive prior results on eventual periodicity, and comparison with memory-dependent variants is essential. Existing paper citations do not by themselves establish novelty. Do not silently change theorem statements or stored certificates.

## Source details

Repository: https://github.com/MonishECE/distance-constrained-subtraction-games
Specific files: `paper/theorems/theorem_A.tex`, `paper/theorems/theorem_B.tex`, `paper/theorems/theorem_C.tex`, `REPRODUCIBILITY.md`, `notes/current_findings.tex`, `paper/README.md`.
