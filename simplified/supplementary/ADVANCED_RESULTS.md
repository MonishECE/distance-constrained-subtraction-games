# Advanced Results and Open Problems (Supplementary)

This page summarizes advanced results from the original Theorem C work that are **not needed** for the simplified main scope.

**Evidence types:**

- **S** = complete symbolic proof in the original manuscript (summarized here).
- **C** = computer-assisted fixed-parameter certificates.
- **O** = open, conjectural, or unproved.

## 1. Immediate upper bound (S)

**Proposition.** If the template `T(k, A)` holds for `D(k, 1)`, then `k < A`.

**Proof.** `T(k, A)` declares `n = A` a losing start, because `A ∈ R = {0, A, k + A + 1}`.
If `k ≥ A`, then removing exactly `A` counters from heap `A` is a legal first move: `1 ≤ A ≤ min(k, A)`.
This leaves heap `0`, where the opponent has no move and loses.
So start `A` would be N, a contradiction. Therefore `k < A`.

**Use:** this immediately rules out `k ≥ A` for any template.
For example, the `A = 54`, `k = 54..57` failures at `n = 54` follow from this proposition.

## 2. Arithmetic collapse (S)

**Setting.** Let `k, A ≥ 1`, `p = 2k + A + 2`, and `R = {0, A, k + A + 1} (mod p)`.
Let `f(n)` be the binary indicator of membership in `R` modulo `p`.

**Proposition.** `f` has a smaller positive period if and only if `k = A − 1`.
In that case `p = 3A`, `R = {0, A, 2A}`, and the least positive period is `A`.

**Proof.**

- The residues satisfy `0 < A < k + A + 1 < p`, so `R` has exactly three elements.
- Suppose a shift by `d`, `1 ≤ d ≤ p − 1`, preserves `R`.
  Translation by `d` on `Z/pZ` has orbits of equal size, dividing `|R| = 3`.
  A nonzero translation has no fixed point, so every orbit length is `3`.
  Thus `R` is one orbit `{0, p/3, 2p/3}`.
- The residues must match: `A = p/3` (or `A = 2p/3`, which is larger than `p/3`; since `A < p` and the smaller positive residue is `A`, we get `A = p/3`).
  So `3A = 2k + A + 2`, which gives `k = A − 1`.
- Conversely, if `k = A − 1`, then `p = 3A` and `R = {0, A, 2A}`.
  Membership depends only on `A | n`, so `A` is a period.
  It is the least positive period because among `1, ..., A − 1` only residue `0` modulo `A` is selected; no smaller positive shift preserves `{0}` modulo `A`.

**Use:** for the collapse cases `k = A − 1`, the least starting period is `A`, while the full-state certificate uses displacement `p = 3A`.
This is why the least starting period need not equal the full-state period.
For example, `A = 54`, `k = 53`: full-state displacement `162`, least starting period `54`.

**Caution:** the arithmetic collapse tells when the *indicator* of `R` has a smaller period.
It does not prove that `T(k, A)` itself holds; a game certificate is still needed.

## 3. Lower-boundary mechanism (S)

**Proposition.** Let `e ≥ 10` be an even right endpoint of a maximal 1-run of the universal indicator `r`, with `r(e/2) = 0`.
Then for every `A > e`, the template `T(e − 1, A)` fails at `n = e`: it predicts N, but `e` is a P-position.

**Proof sketch.**

- In `D(e − 1, 1)`, rows below `e` are the universal rows restricted to previous removals at most `e − 1`; the removal `r = e` is illegal.
- A removal `r < e` belongs to `A_e` exactly when `r ∈ Q_(e−r)`; the restriction to `s ≤ e − 1` does not affect this test because `r ≤ e − 1`.
- If `e − r ≥ 5`, Theorem C's universal shape forces `|2r − e| ≤ 1`; if `1 ≤ e − r ≤ 4`, then `r ≥ e − 4 ≥ 6` while `Q_(e−r) ⊆ {1, ..., 4}`.
- Since `e` is even and `Q_(e/2) = ∅` (that is, `r(e/2) = 0`), there is no P-reaching removal, so `A_e = ∅`.
  Thus start `e` is P.
- On the other hand, `p = 2(e − 1) + A + 2 > e`, so `e mod p = e`.
  Since `A > e`, we have `e ∉ {0, A, e + A}`, so `T(e − 1, A)` predicts N.

**Use:** for the certified intervals with `j ≥ 5`, this explains the adjacent lower-boundary failures.
The `j = 3` boundaries are checked separately.
The proposition does **not** exclude disconnected valid intervals at smaller `k`.

## 4. Upper boundary: observed mechanism and open formula (partly O)

**Observed mechanism (checked for `j = 7, 9, 11, 13`).**
At `k = K_j + 1`, the first counterexample is at

    n = p + A_(j,1),

with the removal `A_(j,1)/2` belonging to `Q_(p + A_(j,1)/2)` in the finite game.
So removing it leads to a losing state and is a winning first move.
For `j = 13`, this membership is absent at `k = 20025` and present at `k = 20026`, where `p = 61900` and the counterexample is `n = 83746`.

**Deficits observed:**

| `j` | `A_(j,1)` | `K_j` | `d_j = A_(j,1) − K_j` |
|---:|---:|---:|---:|
| 3 | 22 | 17 | 5 |
| 5 | 86 | 78 | 8 |
| 7 | 342 | 313 | 29 |
| 9 | 1366 | 1251 | 115 |
| 11 | 5462 | 5007 | 455 |
| 13 | 21846 | 20025 | 1821 |

**Open:** no closed form for `K_j` is proved in the repository.
The cases `j = 3` and `j = 5` have different failure modes (`n = A + k + 1` and `n = 2p`, respectively).

**Proposed deficit formula (conjecture, for odd `j ≥ 7`):**

    d_j = (2^(j+1) + δ_j) / 9,   δ_j = 5, 11, −1 for j ≡ 1, 3, 5 (mod 6);

equivalently

    K_j = (11 · 2^(j+1) + ε_j) / 9,   ε_j = 1, −5, 7.

Status of evidence, from [notes/ENDPOINT_LAW_REVIEW.md](../../notes/ENDPOINT_LAW_REVIEW.md):

- formula matches nine documented endpoint values `j = 7..23` (arithmetic check only);
- twelve exact row transitions at the endpoint and adjacent parameter pass for `j = 7, 9, 11, 13, 15, 17`;
- fixed-`k` endpoint certificates exist for both `j = 25` endpoints (`K_25 = 82021945`); interior `k` values after `j = 13` remain open; `K_27 = 328087779` is an arithmetic prediction only;
- **no proof** of the law exists; the missing step is a parameter-uniform transition-row induction.

**Critical warnings:**

- The naive scaling `(k, A) ↦ (4k + 2, 4A − 2)` fails at `j = 11`: the naive image of the upper endpoint `K = 5007` is `20030`, but `k = 20026` already fails at `n = 83746`.
- Membership at the upper boundary is **not monotone in `k`**.
  Binary search and monotonicity arguments are invalid.

**Status:** **conjecture / open**. Do not present the endpoint law or the Gold/Silver claims as theorems.

## 5. Genuine/non-genuine triples conjecture (O)

**Conjecture (original manuscript).** For every odd `j ≥ 3`, the three universal 1-run starts of group `j` produce **exactly two genuine regimes and one collapse-only value**.
The certified intervals and collapse cases through `j = 13` support this pattern.

**Status:** open.
The certificates through `j = 13` do not exclude additional intervals or genuine parameters at the third value.
They also do not prove that no genuine regime exists at an `A` that is not a universal 1-run start.

## 6. Missing uniform proof: what is needed

The exact missing lemma (from the endpoint review) is:

> For each odd `j ≥ 7`, derive a symbolic piecewise-affine description of the finite rows `Q_n(k, 1)` uniformly for `k_min(j) ≤ k ≤ K_j`, and prove each branch is stable under the exact recurrence.

It must show both:

1. a repeated `k`-row window and a complete starting bridge for every `k` in the interval; and
2. the first failure at `k = K_j + 1`, including the correction determined by `j mod 6`.

Endpoint certificates alone do not prove the interior.
Membership tests at the upper boundary are not monotone in `k`, so binary search and monotonicity arguments are invalid.

## 7. Sources

- `paper/theorems/theorem_C.tex`: universal row theorem, run hierarchy, certified hierarchy theorem, upper-bound proposition, collapse proposition, lower-boundary proposition, open conjecture.
- [notes/ENDPOINT_LAW_REVIEW.md](../../notes/ENDPOINT_LAW_REVIEW.md): endpoint-law evidence, failed naive generalization, exact missing lemma.
- `audit/TECHNICAL_APPENDIX.md`: evidence classes for each claim.
- [RUN_HIERARCHY.md](RUN_HIERARCHY.md) and [REGIME_CERTIFICATES.md](REGIME_CERTIFICATES.md): companion supplementary pages.
- [../THEOREM_C.md](../THEOREM_C.md): simplified proof of the universal recurrence.
