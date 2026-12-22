# Proof Dependencies

This document lists what each retained result uses.
It also checks for missing assumptions and circular reasoning.

**Legend for evidence type:**

- **S** = complete symbolic proof.
- **C** = computer-assisted proof: exact finite certificate plus a valid general induction argument.
- **O** = open, conjectural, or not retained in the main scope.

## 1. Dependency map

![Proof dependency map](figures/proof_dependencies.svg)

The map is a summary.
The table below is the authoritative list.

## 2. Result and dependency table

| ID | Result | Depends on | Does not use | Evidence | Location |
|---|---|---|---|---|---|
| A0 | Game rules, states, P/N, `Q_n`, `A_n` | Definitions only | — | S | [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md) |
| A1 | Theorem A: exact interval formula | A0, basic interval arithmetic | Periodicity, templates, computers | S | [THEOREM_A.md](THEOREM_A.md) |
| A2 | Lemma A2: finite memory | A0, A1 | Periodicity | S | [THEOREM_A.md](THEOREM_A.md) |
| A3 | Theorem A3: eventual periodicity | A2, pigeonhole principle, induction | A least-period formula, Theorem B, Theorem C | S | [THEOREM_A.md](THEOREM_A.md) |
| A4 | Corollary A4: `m = 1` row size ≤ 3 | A1 | — | S | [THEOREM_A.md](THEOREM_A.md) |
| B1 | Lemma B1: window repetition | A1, A2, strong induction | A3, the three-residue formula | S | [THEOREM_B.md](THEOREM_B.md) |
| B2 | Lemma B2: starting-position bridge | B1, definition of start P | The three-residue formula | S | [THEOREM_B.md](THEOREM_B.md) |
| B3 | Finite certificates for 21 `k` values | Exact integer solver; checks of window and bridge | A3 as a proof of a specific period | C | `data/certificates/theorem_B_audit.csv`; `methodology/theorem_B/verify_theorems_ab.py` |
| B4 | Least starting period `2k + 88` | B3, shift-orbit lemma | — | S + C | [THEOREM_B.md](THEOREM_B.md) |
| C1 | Lemma C1: universal interval formula | Same proof as A1 for `D(∞,1)`; `Q_0` checked separately | Finite `k`; templates | S | [THEOREM_C.md](THEOREM_C.md) |
| C2 | Lemma C2: finite-game restriction for `n ≤ k` | A1, C1, induction | Templates | S | [THEOREM_C.md](THEOREM_C.md) |
| C3 | Lemma C3: base rows `0..9` | C1, direct computation | Recurrence | S | [THEOREM_C.md](THEOREM_C.md) |
| C4 | Lemma C4: candidate removals for `n ≥ 10` | C1, C3, strong induction on row shape | Even/odd recurrence as an assumption | S | [THEOREM_C.md](THEOREM_C.md) |
| C5 | Lemma C5: even step | C4 | Odd step | S | [THEOREM_C.md](THEOREM_C.md) |
| C6 | Lemma C6: odd step | C4 | Even step | S | [THEOREM_C.md](THEOREM_C.md) |
| C7 | Theorem C: universal row theorem and recurrence | C3, C4, C5, C6, strong induction | A3, B, templates, run hierarchy, endpoint laws | S | [THEOREM_C.md](THEOREM_C.md) |
| S1 | Run hierarchy (supplementary) | C7, doubling lemma | B, endpoint laws | S | [supplementary/RUN_HIERARCHY.md](supplementary/RUN_HIERARCHY.md) |
| S2 | Regime certificates, 10,323 pairs (supplementary) | B1, B2, C7 run starts, finite certificates | Endpoint laws | C | [supplementary/REGIME_CERTIFICATES.md](supplementary/REGIME_CERTIFICATES.md) |
| S3 | Arithmetic collapse (supplementary) | Modular arithmetic, orbit argument | Game certificates for sufficiency | S | [supplementary/ADVANCED_RESULTS.md](supplementary/ADVANCED_RESULTS.md) |
| O1 | Upper endpoint law / deficits | Not proved; would need parameter-uniform transition-row induction | — | O | [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md) |
| O2 | Silver claim (uniform failure at `K_j + 1`) | Only finite local checks; no uniform proof in repository | — | O | [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md) |
| O3 | Gold claim (template true on `[1, K_j]`) | Not proved; historical notes overstate it | — | O | [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md) |

## 3. Detailed check for each retained theorem

### Theorem A

**Statement:** interval formula, finite memory, eventual periodicity.

**Dependencies:**

1. The definitions of `Q_n`, `A_n`, P-position, and legal move.
2. The absolute-value equivalence `|r − s| ≤ m ⇔ r − m ≤ s ≤ r + m`.
3. The intersection rule for intervals.
4. The pigeonhole principle.
5. Induction.

**No circular reasoning:** the proof of A1 uses only the move rule and definitions.
It does not assume that rows are intervals; it proves that they are.
A2 uses A1 only after A1 is proved.
A3 uses A2 and a finite counting argument.

**Edge cases checked:**

- `n = 0`: `A_0 = ∅`, `Q_0` is full. The formula covers this as the "`A_n = ∅`" case.
- `A_n ≠ ∅` but the clipped interval covers all of `{1, ..., k}`: `Q_n` is full, and the theorem allows this (example `D(3,1)`, `n = 4`).
- Lower endpoint greater than upper endpoint: interval is empty; allowed.
- `k = 1`, `m = 0`: the proof still applies; `2^(k²) = 2` windows; eventual periodicity holds.

**Missing assumptions:** none found.
The theorem requires `k ≥ 1`, `m ≥ 0`, `n ≥ 0`. The game definition supplies these.

### Theorem B

**Statement:** for each `k = 58, ..., 78`, `start(n)` is P iff `n mod (2k + 88) ∈ {0, 86, k + 87}`; least starting period is `2k + 88`.

**Dependencies for one fixed `k`:**

1. A1 gives the exact recurrence used by the solver and by the window induction.
2. B1 (window repetition) is proved for all fixed `k` and `m`; it uses A1 and strong induction.
3. B2 (starting bridge) is proved for all fixed `k` and `m`; it uses B1.
4. A finite computation checks:
   - the `k` row equalities at `t` and `t + p`;
   - the starting formula for all `n = 0, ..., t + k + p − 1`;
   - the outputs agree with independent solvers.
5. The least-period argument uses residues modulo `p` and the shift-orbit fact.

**No circular reasoning:**

- B1 and B2 do not assume the formula.
- The finite check verifies the formula only on a finite prefix; B2 extends it to all `n`.
- The least-period proof does not use the finite check; it is an independent modular argument.
- The script finds a window witness by searching rows computed from A1, not by assuming that a period exists.

**What is not proved uniformly:** the existence of the window and the bridge for arbitrary `k` is not proved symbolically.
It is checked separately for each of the 21 values.

**Missing assumptions:** the theorem is for `m = 1` only.
The range is exactly `58 ≤ k ≤ 78`.
The certificate assumes the exact integer solver is correct; this is mitigated by three independent implementations in the repository and by the independent set solver in this package.

**Boundary checks:** `k = 57` fails at `n = 58`; `k = 79` fails at `n = 492`.
So the contiguous interval cannot be extended at either end.

### Theorem C

**Statement:** universal row shape for `n ≥ 5`, recurrence for `t ≥ 5`, base values `r(0..9)`.

**Dependencies:**

1. C1: same interval proof as A1, applied to the universal game. `Q_0` is treated separately because `A_0 = ∅` gives the infinite row `{1, 2, ...}`.
2. C2: finite restriction for `n ≤ k` (used for interpretation, not for the universal recurrence).
3. C3: direct base rows `0..9`.
4. C4: candidate removals for `n ≥ 10`; it assumes the shape claim for all `5 ≤ j < n`, which is the strong induction hypothesis, and handles the small children `0 ≤ j ≤ 4` explicitly.
5. C5: even step; uses C4 and the interval formula.
6. C6: odd step; uses C4 and the interval formula.
7. Strong induction on `n ≥ 5` combines C3–C6.

**No circular reasoning:**

- The recurrence is not assumed in C4; C4 derives the candidate list from the shape of earlier rows.
- C4 uses the induction hypothesis only for indices `5 ≤ j < n`.
- For `n = 10`, the midpoint index is `t = 5`; for `n = 11`, the midpoint indices are `5` and `6`; both are in the base range.
- The odd step uses `r(t)` and `r(t + 1)`, both smaller than `n` for `n ≥ 11`.
- The recurrence for `t ≥ 5` calls only `r(t)` and `r(t + 1)` with `t ≥ 5`, so it never calls `r(0..4)` directly.
  The values `r(0..4)` are still part of the theorem's initial data: they are needed to state the full sequence from `n = 0` and to compute the base rows `Q_0, ..., Q_9`.
  The proof of the shape claim for `n ≥ 5` uses the shape claim only for `j ≥ 5`; the rows `Q_0, ..., Q_4` are handled directly in C3 and in the small-child case of C4.
- The theorem does not use Theorem B, the three-residue template, the run hierarchy, or any endpoint claim.

**What is not claimed by Theorem C:**

- It does not claim that `r(n) = 1` means start `n` is P.
- It does not claim any finite-game template for any `(k, A)`.
- It does not claim the run hierarchy formulas; those are a separate supplementary result `S1` proved from C7.

**Missing assumptions:** the universal game `D(∞, 1)` has `m = 1`; the game distance parameter is not free in this theorem.
The recurrence requires `t ≥ 5`.
The base values are required.

## 4. Items that are not dependencies

The following items are not used by any retained main proof:

| Item | Why it is not a dependency |
|---|---|
| Endpoint law / deficit conjecture | Unproved; would require a parameter-uniform transition-row induction. |
| Silver claim | Historical claim; only finite local checks in the repository; no uniform proof. |
| Gold claim | Historical claim; sufficiency on `[1, K_j]` not proved. |
| Theorem D as a standalone result | It is the `A = 214` case already inside the finite regime certificates; not a separate proof step. |
| First, second, third, fourth losing-heap extensions | Supplemental fixed-parameter or conditional results; outside this package. |
| `m = 2` extension | Bounded computational and fixed-`k` certificates; no general theorem. |
| Run hierarchy formulas | Supplementary; downstream of Theorem C, not upstream. |
| 10,323 regime certificates | Supplementary finite certificates; not used to prove A, B, or C. |
| Affine track catalogs | Exploratory computational evidence; not used in any proof. |
| Rejected impact paper | Rejected for false and unsupported claims; not used. |

## 5. Check for missing assumptions and hidden quantifiers

| Question | Answer |
|---|---|
| Are `k`, `m`, `n`, `s`, `r` ranges stated? | Yes: `k ≥ 1`, `m ≥ 0`, `n ≥ 0`, `1 ≤ s ≤ k` in finite games, `1 ≤ r ≤ min(k, n)`. In the universal game, `s ≥ 1` and `1 ≤ r ≤ n`. |
| Does Theorem A handle `n = 0`? | Yes: `A_0 = ∅`, `Q_0 = {1, ..., k}`. |
| Does Theorem C handle `n = 0`? | Yes: `Q_0 = {1, 2, ...}`, `r(0) = 1`; the shape claim starts at `n = 5`. |
| Is the range `t ≥ 5` checked for sharpness? | Yes: both formulas fail at `t = 4`; see EX-C4. |
| Does any proof assume the conclusion? | No. See the detailed checks above. |
| Does any proof confuse `Q_n` with a starting outcome? | No. Starting outcomes are defined by `A_n = ∅`, and `r(n)` is defined by `Q_n ≠ ∅`. The distinction is stated in Theorem C, Section 8. |
| Does any proof confuse a full row with `A_n = ∅`? | No. Theorem A says `A_n = ∅` implies full; the converse is not used and is false in general. |
| Is the bridge endpoint inclusive? | Yes: check `0 ≤ n ≤ t + k + p − 1`, inclusive. |
| Does the finite certificate depend on a period search that could miss a multiple? | For Theorem B, the certificate uses the stated `p = 2k + 88` and checks the window at `t`; it does not assume a starting period is a full-state period. The `k = 53` supplementary example illustrates why that matters. |
| Do the 21 certificates cover `k` outside `58..78`? | No. The boundaries fail at `k = 57` and `k = 79`. |
| Are computational checks distinguished from proof? | Yes. Evidence types S, C, O are used in this package; see [LIMITATIONS.md](LIMITATIONS.md) and [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md). |

## 6. What breaks if a dependency is removed

| Remove this | Effect |
|---|---|
| A1 interval formula | A2, B1, B4, and C2 lose their row-shape tool; the finite-game part of Theorem B and the connection in C2 fail. C1 is proved independently by the same interval argument, so the universal chain C1 → C4–C7 still stands if C1 is kept. Without C1, C4–C7 lose their row-shape tool. |
| A2 finite memory | A3 and B1 lose the deterministic successor property. |
| Pigeonhole principle | No proof of existence of a repeated window in A3; B still has explicit finite window witnesses, but the general eventual periodicity theorem A3 fails. |
| B1 or B2 | The finite certificates for Theorem B prove only finitely many starting outcomes; the all-`n` conclusion is lost. |
| C4 candidate lemma | C5 and C6 have no reduction of `A_n` to the midpoint values; the recurrence is not proved. |
| Base rows C3 | The induction has no base; the values `r(5..9)` and the failures at `t = 4` would be unsupported. |
| Universal game restriction `m = 1` | The numbers `1` in `|r − s| ≤ 1` and the `3`-entry bound no longer apply; the recurrence is specific to `D(∞, 1)`. |
| Everything in supplementary or excluded lists | The three retained theorems still stand. This is the point of the simplified scope. |
