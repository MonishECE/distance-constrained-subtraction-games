# Excluded Material and Preserved Alternatives

This file lists material that is **outside the simplified main scope**.
It also states the honest status of each item.

**Nothing was deleted.**
The original research, proofs, data, and certificates remain in the repository on branch `education/theorem-a-first`.
The `main` branch was not changed.

**Three categories:**

1. **Moved to supplementary:** advanced proved results and fixed-parameter certificates that are real mathematics but are not needed for the main three theorems.
   See [supplementary/README.md](supplementary/README.md).
2. **Excluded from the main scope but preserved:** partial, conditional, fixed-parameter, or open research that students may study later.
3. **Rejected:** material with false, unsupported, or overstated claims. It is preserved as a negative finding and is not used.

## 1. Summary table

| Item | Original location | Status | Why not in the main scope |
|---|---|---|---|
| Theorem D as a standalone result | `audits/2026-10-12/distance-subtraction-audit-2026-10-12.md`, `paper/theorems/theorem_C.tex`, `audit/REPOSITORY_AUDIT_2026_12.md` | Valid fixed-parameter result (`A = 214`, `k = 170..213`, 44 certificates), already inside the hierarchy | Redundant as a standalone theorem; it is one case of the `A = 214` regime inside the 10,323 certified pairs |
| First losing-heap extension | `DCSG Research Update/research/phase10/docs/FIRST_LOSS_THEOREM.md` | Symbolic, conditional on Theorem C; family-specific | Advanced; requires the full run hierarchy and regime setup; not needed for A, B, or C |
| Second losing-heap extension | `DCSG Research Update/research/phase11/docs/THEOREM_11_SECOND_LOSS.md` | Symbolic conditional results for stated families; `A = 22` seven-entry table mostly computational | Advanced and conditional; not a uniform theorem |
| Third losing-heap extension | `DCSG Research Update/research/phase11/docs/THIRD_LOSS_FAMILY0.md` | Symbolic for the family-0 interval, conditional on earlier results | Advanced and family-specific |
| Fourth losing-heap extension | [notes/A14_FOURTH_LOSS.md](../notes/A14_FOURTH_LOSS.md) | Fixed-`k` computer-assisted results for `k = 10..13`; symbolic row identities open | Fixed-parameter only; no uniform theorem |
| `m = 2` investigations | [notes/M2_EXTENSION.md](../notes/M2_EXTENSION.md), `data/certificates/m2_small_checks.json` | 14 reproduced scans; 8 fixed-`k` certificates; 6 computational-only cases | Bounded evidence; no general theorem; Gurvich already reports `m = 2` experiments |
| Silver endpoint claim | [SILVER_CLAIM_VERIFICATION.md](../SILVER_CLAIM_VERIFICATION.md), [FINAL_STATUS.md](../FINAL_STATUS.md) | Unproved/uniform claim with local checks for `j = 7, 9, 11, 13` and fixed endpoint probes | Historical "VERIFIED" label is not supported by a uniform proof |
| Gold endpoint claim | [notes/GOLD_CLAIM_README.md](../notes/GOLD_CLAIM_README.md) | Sufficiency not verified; historical "complete proof" overstates the evidence | Later repository status says the template sufficiency on `[1, K_j]` is not verified |
| Unproved uniform endpoint laws | [notes/ENDPOINT_LAW_REVIEW.md](../notes/ENDPOINT_LAW_REVIEW.md) | **Conjecture**; missing parameter-uniform transition-row induction | Must not be presented as a theorem |
| Redundant exploratory simulations | `results/affine/`, `data/comparison/`, `data/` scans, `src/large_scale_checks.py` | Computational evidence only | Not symbolic theorems; main scope does not need them |
| Rejected impact paper | [notes/rejected/impact_paper.unsupported.tex.txt](../notes/rejected/impact_paper.unsupported.tex.txt), [notes/rejected/README.md](../notes/rejected/README.md) | **Rejected** | False and unsupported claims; incorrect legal-move example; invalid LaTeX |
| Full original manuscript and all supplements | `paper/`, `overleaf/`, `DCSG Research Update/`, `notes/`, `data/`, `src/`, `methodology/` | Preserved unchanged | Complete original research remains available through the root [README.md](../README.md) |

**Moved to supplementary, not excluded:**

- the infinite run hierarchy (proved corollary of Theorem C);
- the 10,323 fixed-parameter regime certificates;
- the eight separate collapse certificates;
- the additional `A = 14, k = 13` certificate;
- the arithmetic collapse, lower-boundary and upper-boundary results.

These appear in [supplementary/README.md](supplementary/README.md).

## 2. Theorem D

**What it is.** The original audit records Theorem D as the formula for `D(k, 1)` with `170 ≤ k ≤ 213` (the `A = 214` family), supported by 44 fixed-parameter certificates.
The December 2026 repository audit concludes that `A = 214`, `k = 170..213` is already in the maintained hierarchy, so a dedicated D-only verifier adds no new result.

**Status:** valid computer-assisted fixed-parameter result, inside the 10,323 certified pairs.

**Why excluded:** it is redundant as a standalone theorem in the simplified package.
The case `A = 214` appears in the supplementary hierarchy table in [supplementary/REGIME_CERTIFICATES.md](supplementary/REGIME_CERTIFICATES.md).
No separate Theorem D is needed to prove Theorem A, B, or C.

## 3. First, second, third, and fourth losing-heap extensions

**What they are.** Later research notes study the first, second, third, and fourth positive losing starting heaps for families of `(k, A)`.

**Status (per the repository audit):**

- First-loss theorem: complete symbolic proof, conditional on Theorem C; the Phase 10 small-child exposition gap was clarified.
- Second- and third-loss theorems: symbolic proofs for stated families, conditional on earlier results. The `A = 22` seven-entry second-loss table is computational evidence only, except the separate symbolic `k = 15` and `k = 17` arguments.
- Fourth loss: fixed-`k` computer-assisted results for `A = 14`, `k = 10..13`. The four row identities needed for a fully symbolic derivation are still open.
- The independent review found no fatal error in the conditional proofs, but they are not uniform theorems for all parameters.

**Why excluded:** these results need the regime setup and several layers of conditions.
They are not part of the 50/20/30 main explanation, and leaving them out keeps the core three theorems defensible and teachable.
The full original files are preserved.

**Additional fixed-`k` certificate outside the 10,323 count:** `A = 14, k = 13`.
It has a 13-row full-state repetition with displacement `210 = 5 × 42` at `t = 0`, bridge through `222`, and least starting period `14`.
See [notes/A14_FOURTH_LOSS.md](../notes/A14_FOURTH_LOSS.md).
It is not needed for the main scope.

## 4. `m = 2` investigations

**What they are.** A bounded study of `D(k, 2)` for `k = 2, ..., 15`, reproducing stored scans through `n = 10,000`.

**Status:**

- All 14 scans reproduce their stored preperiod, period, and residues.
- 8 cases have fixed-`k` certificates plus induction: `k = 2, 3, 10, 11, 12, 13, 14, 15`.
- 6 cases (`k = 4, ..., 9`) have computational support only under the bounded search; no repeated-window witness was found within four times the candidate starting period.
- No general `m = 2` formula or theorem is proved.
- Gurvich 2012 already reports `m = 2` experiments, so the general `m = 2` question is not new territory.

**Why excluded:** the evidence is bounded and partly computational only; a general theory is open.
See [notes/M2_EXTENSION.md](../notes/M2_EXTENSION.md).

## 5. Silver endpoint claim

**The historical claim.** `SILVER_CLAIM_VERIFICATION.md` and `FINAL_STATUS.md` state:

> "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (`k = K_j + 1` for `j ≡ 3 mod 6`), and certified the listed fixed parameters."

**What actually exists in the repository:**

- Parameter formulas and arithmetic checks for `j = 9` (17/17 Python checks).
- A C++17 bitset checker that verifies local row claims for `j = 7, 9, 11, 13`.
- Local row claims at `k = K_j` and `k = K_j + 1` for those four values.
- Additional fixed-parameter endpoint probes for `j = 15, 17, 19, 21, 23` (endpoints only, not full intervals), and fixed-`k` endpoint certificates for both endpoints at `j = 25`.
- Proof sketches and a proposed induction.

**What does not exist:** a complete parameter-uniform proof of the local-row lemma for all odd `j ≡ 3 (mod 6)`.
The repository audit classifies all uniform transition-row claims as "computational support only".
The same `FINAL_STATUS.md` that calls Silver "VERIFIED" also admits that sufficiency on `[1, K_j]` is not verified and that "the template formula appears to be asymptotic, not exact for small `n`".

**Status in this package:** **unproved/overstated**, not a theorem.
Finite checks for several `j` do not prove an infinite family.
Students must not present the Silver claim as proved.
The full original files are preserved; the historical `VERIFIED` label is recorded as a research-integrity problem.

## 6. Gold endpoint claim

**The historical claim.** `notes/GOLD_CLAIM_README.md` calls itself a "complete, verified proof" that for every odd `j ≥ 7` with `j ≡ 3 (mod 6)`:

1. the template `T(k, A_j)` is true for all `k ∈ [1, K_j]`; and
2. it is false at `k = K_j + 1`.

**What the repository itself says:**

- `FINAL_STATUS.md`: "Sufficiency on `[1, K_j]`: NOT VERIFIED (template appears asymptotic for small k)."
- `audit/REPOSITORY_AUDIT_2026_12.md`: "Endpoint values beyond their exact fixed-k certificates, the modulus-six law, and all uniform transition-row claims" are computational support only.
- `notes/ENDPOINT_LAW_REVIEW.md`: "Status: Conjecture. No uniform game theorem is proved here."

**Why the label is wrong:** checking `k = 1..100` for `j = 9` and verifying local rows at four `j` values does not prove the statement for every `k` from `1` to `K_j`, and does not prove it for every `j`.
The file `VERIFICATION_FINDINGS.md` also records a template-versus-universal-sequence mismatch caused by confusing the row indicator with starting outcomes; see [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md).

**Status in this package:** **unproved/overstated**, not a theorem.
Preserved, not used, not presented as a result.

## 7. Unproved uniform endpoint laws

**Source:** [notes/ENDPOINT_LAW_REVIEW.md](../notes/ENDPOINT_LAW_REVIEW.md).

**The proposed deficit formula (for odd `j ≥ 7`):**

- `A_j = (2 + 8 · 2^j) / 3`;
- `d_j = A_j − K_j`;
- proposed: `d_j = (2^(j+1) + δ_j) / 9`, with `δ_j = 5, 11, −1` for `j ≡ 1, 3, 5 (mod 6)`;
- equivalently `K_j = (11 · 2^(j+1) + ε_j) / 9`, with `ε_j = 1, −5, 7`.

**What is checked:**

- The proposed formula matches the nine documented endpoint values from `j = 7` through `j = 23` (arithmetic check).
- Twelve exact side-by-side row transitions passed at the endpoint and the adjacent parameter for `j = 7, 9, 11, 13, 15, 17`.
- Fixed-`k` endpoint certificates exist for `j = 25` (`K_25 = 82021945`); `K_27 = 328087779` is an arithmetic prediction without a fresh endpoint check in that audit.
- The interior `k` range after `j = 13` is not certified by these endpoint checks.

**Why it is not a theorem:** the missing step is a **parameter-uniform transition-row induction** for `k_min(j) ≤ k ≤ K_j`.
It must prove both the repeated window/bridge for every `k` in the interval and the first failure at `K_j + 1`, including the correction from `j mod 6`.

**Failed naive generalization:** validity at `(k, A)` cannot simply be mapped to `(4k + 2, 4A − 2)`.
At `j = 11`, the naive image of the upper endpoint `K = 5007` is `20030`, but `k = 20026` already fails at `n = 83746`.

**Monotonicity warning:** membership tests at the upper boundary are **not monotone in `k`**.
Binary search and monotonicity arguments are invalid.

**Status in this package:** **conjecture / open**, excluded from the main scope.

## 8. Redundant exploratory simulations

Examples: `results/affine/`, `data/comparison/m0_m1_m2_k2_15_n10000_scan_results.csv`, `src/large_scale_checks.py`, and many exploratory scans under `data/` and `notes/`.

**Status:** computational evidence or consistency checks only.
The repository audit classifies affine track-only classifications without residual points as "computational support only".
The large-scale check of the universal recursion through `n = 10^7` is useful supporting evidence for the run hierarchy, but the proof is symbolic.

**Why excluded:** the main scope does not depend on them; they are not proofs.
They remain available in the original repository.

## 9. Rejected impact paper

**Location:** [notes/rejected/impact_paper.unsupported.tex.txt](../notes/rejected/impact_paper.unsupported.tex.txt) and [notes/rejected/README.md](../notes/rejected/README.md).

**Status:** rejected. It is not a manuscript, a release asset, or a source of approved claims.
It is preserved unchanged as a negative finding.

**Reasons for rejection (from the repository):**

- unsupported claims of more than 120 forks/stars, worldwide course use, workshops, and external citations;
- unsupported practical applications and originality claims;
- an incorrect legal-move example for `k = 5, m = 2, s = 3`: both `r = 1` and `r = 5` have distance `2`, so neither satisfies `|r − s| > 2`; there are **no legal moves**;
- an overstated Theorem A;
- an incorrect statement that `j = 13` added more than 10,000 pairs (the actual number is 7,740);
- invalid LaTeX, including an undefined `Theorem` environment.

**Why it matters:** this is an example of a claim that uses confident words but fails a direct check against the game rule.
It shows why independent verification and honest classification are required.

## 10. What is preserved where

- Root [README.md](../README.md) has links to the complete original research.
- [paper/main.tex](../paper/main.tex) and [paper/MANUSCRIPT_CHANGE_REPORT.md](../paper/MANUSCRIPT_CHANGE_REPORT.md) remain canonical for the original manuscript.
- `notes/ENDPOINT_LAW_REVIEW.md`, `notes/GOLD_CLAIM_README.md`, `SILVER_CLAIM_VERIFICATION.md`, `FINAL_STATUS.md`, `VERIFICATION_FINDINGS.md`, `notes/A14_FOURTH_LOSS.md`, and `notes/M2_EXTENSION.md` are unchanged.
- `audit/REPOSITORY_AUDIT_2026_12.md` and `audit/TECHNICAL_APPENDIX.md` record the independent repository review.
- `data/`, `results/`, `DCSG Research Update/`, `src/`, `methodology/`, and `tests/` are unchanged.

**Rule for students:** if you later use any excluded item, do not copy its historical label.
State its evidence class and read the original file first.
