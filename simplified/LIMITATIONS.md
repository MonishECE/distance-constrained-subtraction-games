# Limitations

This document states what the simplified package does **not** prove or claim.
Read it before presenting any result.

## 1. Scope boundaries

**Retained in the main simplified package:**

| Result | Evidence type |
|---|---|
| Theorem A: exact interval classification, finite memory, eventual periodicity | Symbolic proof |
| Theorem B: 21 fixed `k` values `58..78`, `m = 1`, template `A = 86`, least starting period | Symbolic lemmas + exact finite certificates |
| Theorem C: universal row shape and even-odd recurrence for `t ≥ 5`, base `r(0..9)` | Symbolic proof |

**Moved to supplementary (preserved, not required for the main results):**

- infinite run hierarchy formulas;
- the 10,323 fixed-parameter regime certificates;
- advanced arithmetic classification and collapse certificates;
- `A = 54`, `k = 53` illustration;
- other finite certificates.

**Excluded from the main research scope:**

- Theorem D as a standalone result;
- first, second, third, and fourth losing-heap extensions;
- advanced `m = 2` investigations;
- Silver endpoint claim;
- Gold endpoint claim;
- unproved uniform endpoint laws;
- redundant exploratory simulations;
- the rejected impact paper with the wrong `D(5, 2)`, `s = 3` example.

All original files remain unchanged in the repository for reference.

## 2. Limitations of Theorem A

| Limitation | Explanation |
|---|---|
| No quantitative period bound | The proof gives `Q_(n + p) = Q_n` for some `p ≤ 2^(k²)` and a start `t` that also depends on `k` and `m`. It does not give a useful size for `t` or `p`, and it does not give the least period. |
| No classification of which intervals occur | The theorem says every row is an interval, empty, or full. It does not say which interval shapes arise for which parameters. |
| No formula for starting outcomes | The theorem describes rows `Q_n`. Starting outcomes need `A_n` and are only known to be eventually periodic with the same period after a shift. |
| Row period and start period are different ideas | A repeated row window with period `p` from `t` gives a starting-position period `p` from `t + k`. The least starting period can be smaller than a certified full-state displacement (`k = 53`, `A = 54`: least starting period `54`, certified full-state displacement `162`). The package does not prove that `162` is the least full-state period there. |
| Bound is not tight | `2^(k²)` is a counting bound from the pigeonhole argument. Actual periods can be much smaller; for example `D(58, 1)` has period `204`, far below `2^(58²)`. |
| Fixed-parameter scope | `k ≥ 1` and `m ≥ 0` are fixed during the proof. The constants are not uniform in `k` or `m`. |
| Full row not equivalent to `A_n = ∅` | `A_n = ∅` implies full, but a full row can occur when `A_n ≠ ∅` (`D(3, 1)`, `n = 4`). Any argument that uses the converse is wrong. |

## 3. Limitations of Theorem B

| Limitation | Explanation |
|---|---|
| Not a uniform symbolic theorem | Each of the 21 values `k = 58, ..., 78` is proved by its own finite certificate. There is no symbolic proof of the window or bridge for arbitrary `k`. |
| Range cannot be extended at either end | `k = 57` fails at `n = 58`; `k = 79` fails at `n = 492`. The formula is proved only for `58 ≤ k ≤ 78`. |
| Constants are not derived | `A = 86`, the bridge offset `88`, and the three residues `{0, 86, k + 87}` are checked for the 21 values. The package does not derive them for a general family. |
| Exact computation is assumed correct | The finite check runs Python integer code. Correctness of the code is a trust assumption, reduced (not removed) by three independent implementations in the repository and the independent set solver in this package. There is no formal proof assistant verification. |
| Only `m = 1` | The certificates cover distance parameter `m = 1`. No claim is made for `m = 0` or `m ≥ 2`. |
| Least full-state period is proved only for `k = 58` | For `k = 58`, the guide proves that both the least starting period and the least eventual full-state period are `204`. For the other 20 values `k = 59..78`, it proves the least starting period `2k + 88`; it does not prove that the certified full-state period is the least full-state period. For `k = 53`, `A = 54`, the certificate has full-state displacement `162` and least starting period `54`; `162` is not proved here to be the least full-state period. |
| Evidence is finite, not statistical | The certificate checks a finite window and bridge with exact integers. It is not a random sample or a Monte Carlo test. |
| Gurvich prior observation | `k = 58` and `k = 59` formulas appear as unproved observations in Gurvich 2012 (per repository review). The contribution is the rigorous proof/certificate and the 21-value range, not first observation. |

## 4. Limitations of Theorem C

| Limitation | Explanation |
|---|---|
| Only `m = 1` | The universal game is `D(∞, 1)`. The recurrence does not apply to `m = 0` or `m ≥ 2`. |
| Only row indicator, not starting outcomes | `r(n)` says whether `Q_n` is nonempty. The universal start is P only at `n = 0`, for every `n ≥ 1` the start is N. `r(n) = 1` does not mean start `n` is P. |
| Does not prove the finite-game template | Theorem C is about unlimited-`k` rows. The finite-game formula `T(k, A)` for starting positions is a separate claim with separate certificates. |
| Sharp threshold `t ≥ 5` | The recurrence fails at `t = 4`: `r(8) = 1` but `1 − r(4) = 0`; `r(9) = 1` but `1 − max(r(4), r(5)) = 0`. |
| Base values must be included | The theorem needs `r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1`. Omitting base data makes the recurrence incomplete. |
| Special row `Q_0` | `Q_0 = {1, 2, 3, ...}` is infinite because `A_0 = ∅`. The finite interval formula must be stated separately for `n = 0`. |
| No closed form for every bit | The recurrence gives an efficient self-similar rule, not a simple closed form for arbitrary `n`. Computing `r(n)` uses the binary expansion of `n` and the base values `0..9`. |
| Automatic-sequence background is prior work | The recurrence is a finite self-similar rule; automatic-sequence theory and finite automata are established. The exact recurrence is the contribution candidate, not the general theory. |
| Run hierarchy is supplementary | Infinite runs and their endpoints are not needed for Theorem C. Their formulas are a separate proved extension and are not in the main scope. |
| Symbolic proof, short but index-heavy | The proof is complete, but students must track weak and strong induction, the `n = 0` case, the `Q_4` exception, and both parities carefully. |

## 5. Proof gaps and open problems

The following are **not proved** in this package or in the repository as uniform results.
Do not present them as theorems.

| Problem | Current status | What would be needed |
|---|---|---|
| Parameter-uniform finite-game template | Open for general `k` and `A`; fixed pairs are certified (10,323 finite pairs in supplementary) | A symbolic transition-window proof valid for all parameters in a stated family |
| Exact range of valid `A` for a given `k` | Partly certified; no general classification | A proof of existence and exclusion; boundary analysis |
| Upper endpoint `K_j` and deficit `d_j = A_j − K_j` | Conjecture, per `notes/ENDPOINT_LAW_REVIEW.md`; proposed formulas match the documented endpoint values for `j = 7..23`, and endpoint certificates were later checked for `j = 25`; the interior `k` range after `j = 13` is not certified, and `K_27` is an arithmetic prediction only | A parameter-uniform transition-row induction with correct boundary terms; membership is not monotone in `k`, so binary search is invalid |
| Naive endpoint mapping `(k, A) ↦ (4k + 2, 4A − 2)` | Fails at `j = 11`: the naive image of the upper endpoint `K = 5007` is `20030`, but `k = 20026` already fails at `n = 83746` | Preserve this counterexample in any proof attempt; no simple scaling argument is valid |
| Silver claim (uniform failure at `K_j + 1` for all `j ≡ 3 mod 6`, `j ≥ 7`) | Unproved; finite local-row checks for `j = 7, 9, 11, 13` and fixed endpoint probes exist | A uniform local-row lemma for all such `j` |
| Gold claim (template true for every `k` in `[1, K_j]`) | Unproved; historical "complete proof" is not supported by the repository's later status files | Uniform sufficiency proof over the whole interval |
| Endpoint law (upper boundary as predicted) | Conjecture per `notes/ENDPOINT_LAW_REVIEW.md` | The missing uniform transition-row induction |
| Exclusion of other valid intervals | Not achieved | A proof that every valid interval belongs to the certified family |
| `m = 2` general theorem | No general theorem; bounded computational scans and some fixed-`k` certificates | A new structural result for `m = 2`; note Gurvich already reports `m = 2` experiments |
| `m ≥ 3` | Not studied as a theorem | New analysis |
| First, second, third losing-heap extensions | Conditional or fixed-parameter results | Reduction to named parameter loci and full proofs |
| Fourth-loss result | Only fixed `k = 10..13` | Uniform proof or clear class of `k` |
| Exhaustive literature originality | Not exhaustive | Search MathSciNet, zbMATH, more languages, full texts |

The simplified package does not need any of these open results to prove Theorem A, Theorem B, or Theorem C.

## 6. Historical claims: status summary

| Historical claim | Status in this package | Reason |
|---|---|---|
| Endpoint law / deficits as a proved universal theorem | **Conjecture / unproved** | `notes/ENDPOINT_LAW_REVIEW.md` calls it a conjecture; missing uniform transition-row induction. The naive mapping `(4k + 2, 4A − 2)` at `j = 11` gives upper endpoint `20030` but `k = 20026` already fails at `n = 83746`. |
| Silver claim "verified and ready for ISEF" | **Unproved / overstated** | Only C++/Python local-row checks for `j = 7, 9, 11, 13` and fixed endpoint probes; the uniform local-row lemma for all odd `j ≡ 3 (mod 6)` is not proved. |
| Gold claim "complete proof" | **Unproved / overstated** | Sufficiency on `[1, K_j]` for all `k` is not established; later repository status says it is not verified. |
| Theorem D as a standalone theorem | **Not retained as standalone** | Its `A = 214` case is inside the fixed-parameter certificate set; redundant in the main scope. |
| `VERIFICATION_FINDINGS.md` claim that the template "fails" by comparing it with `r(n)` | **Category error** | It compares the universal row indicator `r(1) = 1` with template predictions about losing starts in `D(k, 1)`; `r(n)` is not a starting outcome. |
| First/second/third/fourth loss extensions | **Partial / conditional / fixed-parameter** | Not uniform theorems; details in original notes. |
| `m = 2` investigations | **Computational / partial** | Bounded scans and fixed certificates; no general theorem. |
| Rejected impact paper | **Rejected** | Wrong legal-move example `D(5, 2)`, `s = 3` (no legal moves) and unsupported claims. |

## 7. Verification limitations

1. **Self-consistency is not absolute correctness.**
   Independent solvers in this package and the repository agree.
   All implement the same written rules.
   If the written rules were misread in the same way by every implementation, agreement would not detect it.
   Mitigations: the direct set solver follows the literal move rule, hand checks appear in `WORKED_EXAMPLES.md`, and the original manuscript definition is cited.
2. **No formal machine-checked proof.**
   The proofs are written mathematics, not checked by Lean, Coq, or Isabelle.
   Computer-assisted certificates are exact Python integer computations.
3. **Optimized Python.**
   Assertions are disabled by `-O` and `-OO`. The scripts explicitly reject optimized mode.
4. **Benchmark scope.**
   Measurements cover one Python implementation on one machine, `N = 2000`: `m = 1` with `k = 8, 16, 32, 64, 128`, plus control cases `m = 0` and `m = 2` with `k = 8, 16, 32, 64`.
   Counts are deterministic for the stated algorithm and inputs; wall-clock times vary.
   The results do not prove speedup for other languages, other hardware, other `m`, or asymptotic dominance.
   The benchmark includes control cases for `m = 0` and `m = 2` only; no claim is made for `m ≥ 3`.
5. **Finite verification range for illustrations.**
   `verify_examples.py` checks the Theorem A formula against its own direct solver on 2,820 `(k, m, n)` cases in two sweeps: `k = 1..8, m = 0..3, n = 0..60`, and `k = 1..4, m = 0..6, n = 0..30`.
   The script compares direct-solver rows with the interval formula applied to the direct-solver `A_n`; it is not a proof of the general theorem.
   Other illustrative checks run up to `n = 800` (Theorem B starts), `n = 400` (universal sequence and the `k = 53` example), and finite prefixes for small tables and runs (maximal 1-runs through `n = 170`).
   These are checks of examples and consistency; the all-`n` statements rest on the proofs, not on the finite range.
6. **Figures.**
   Figures are drawn by a script from exact data and checked as valid SVG, but their visual layout was generated without human design review.
   Students may redraw them for posters.
7. **Literature.**
   The review is limited to the checked sources; see [ORIGINALITY_REVIEW.md](ORIGINALITY_REVIEW.md).
8. **Source documents.**
   Some original repository notes contain wrong or overstated claims (see Section 6).
   The simplified package classifies them and does not inherit them.

## 8. Competition readiness (estimate, not a guarantee)

| Item | Estimate |
|---|---|
| Mathematical reliability of retained results | Strong: symbolic proofs for A and C; exact computer-assisted proofs for B; independent verifier passes |
| Student accessibility with 30–45 hours per student | Feasible if students write proofs themselves and use the study guide |
| Originality | Moderate: game and some formulas are prior work; interval formula, universal recurrence, and rigorous fixed-parameter proofs are contribution candidates |
| Fair readiness | Depends on student-authored abstract, poster, citations, and oral defense; this package is not a submission |
| DRSEF / TXSEF advancement | **Not guaranteed**; no prediction is made |

**Recommended next steps for the team:**

1. Each student independently reproduces the three proofs on paper.
2. The team writes its own fair materials and citation list.
3. Ask a mentor to challenge the originality and the computer-assisted part.
4. If time remains, study the supplementary run hierarchy and regime certificates, and state clearly that the uniform regime theorem is open.
5. Check current fair rules and AI disclosure requirements before submission.
