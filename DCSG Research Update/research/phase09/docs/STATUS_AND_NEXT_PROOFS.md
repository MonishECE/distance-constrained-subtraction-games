# Research status and proof obligations — Phase 9

The earlier phase results were checked again against their local source files on November 20, 2026. This report does not claim that the original GitHub repository was updated.

## Supported results

1. **Theorems A and B:** Formal structural results and finite-window induction for 21 fixed values of `k`.
2. **Universal recurrence and run hierarchy:** Symbolic proofs in the existing manuscript, checked against separate finite computations.
3. **Ten thousand three hundred twenty-three certificates:** The Phase 5–7 C++ replay reports that all original hierarchy witnesses pass. This phase reran the Phase 7 independent test suite.
4. **First-restricted-heap result:** Symbolic proof and Phase 8 direct checks.
5. **Phase 9 theorems:** Complete zero-run obstruction intervals, a closed-form exclusion count `F_j=2^j-(j+9)/2` for every odd `j>=3`, and a fast exact counter. Verified by an independent digit dynamic program and direct enumeration.
6. **The j=25 lower/upper endpoints:** Phase 8 reports exact fixed-parameter finite-window certificates. This does not certify all interior parameters.

## The most important open theorem

Let `j>=7` be odd, `A_j=(2+8*2^j)/3`, and let `K_j` be the candidate endpoint from the residue-dependent equation. Two statements are **not proved**:

- Every integer `k` between the predicted lower endpoint and `K_j` satisfies the three-residue template.
- For all eligible `j`, `K_j` is the last integer in the specified contiguous regime.

The endpoint formula matches finite data. This does not justify a universal conclusion.

## Proof obligations in the correct order

**P1. Local finite-game rows.** Fix a symbolic `j` and express the rows near `C=10u-6`, where `u=(2+2^(j+1))/3`. Prove the intervals from the exact recurrence without using fitted numerical values.

**P2. No missing removals.** Prove that the stated potential-removal sets contain every move that reaches a losing state. An interval guess is not enough.

**P3. Boundary obstruction.** With P1 and P2, derive the losing state reached by the removal `h=A/2` at `k=K_j+1`. Prove the candidate template fails there for every eligible `j`.

**P4. Positive regime.** For all `k` inside the predicted interval, prove the full-row recurrence has the required periodic pattern. Derive the complete state-row templates or a uniform finite-state invariant.

**P5. Verify the least period and exceptions.** Use the three-residue collapse lemma and check the exceptional groups `j=3,5` separately. Do not assert there are no other disconnected intervals unless this is proved.

**P6. Prior art and student review.** Compare each new theorem with Gurvich (2012) and later work. Record who discovered, proved, verified, and edited each result.

## Original repository integration

The original `MonishECE/distance-constrained-subtraction-games` remains on `main`. The connected GitHub account can read it but the branch-creation action returned HTTP 403. Do not write directly to `main` to bypass this failure.

Once write access for a separate branch is available:

1. Create an independent branch based on `main`.
2. Add the Phase 9 theorem under `docs/` and its test under `tests/`.
3. Add an appendix in `paper/appendices/` after student proof review.
4. Add the test command to CI and reproducibility instructions.
5. Run the original `python src/verify_package.py` and `python src/sync_manuscripts.py --check`.
6. Compile `paper/main.tex` twice. Review the rendered pages and references.
7. Require student review before merging; do not replace canonical historical certificates.

## Documentation style

Target approximately 80% of ASD-STE100 writing principles: short sentences, active voice, defined terms, and consistent symbols. This is not a certified ASD-STE100 compliance claim.
