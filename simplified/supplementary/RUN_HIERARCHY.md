# Run Hierarchy (Supplementary)

**Status:** proved symbolic corollary of Theorem C in the original manuscript (`paper/theorems/theorem_C.tex`, Corollary "Run hierarchy").
**Main scope:** not required for Theorem C.
**Evidence type:** `S` (symbolic proof).

This page summarizes the formulas for all maximal runs of the universal row indicator `r(n)`.
It does not replace the original proof.

## 1. Definitions

The **universal game** `D(∞, 1)` allows removals `1 ≤ r ≤ n` with `|r − s| > 1` after a previous removal `s`.
`Q_n` is the set of previous removals `s ≥ 1` such that `(n, s)` is a P-position.
The **row indicator** is

    r(n) = 1  if Q_n ≠ ∅,
    r(n) = 0  if Q_n = ∅.

This is **not** a starting-position outcome.
In the universal game, the unrestricted start `n` is P only for `n = 0`.

A **1-run** is a maximal interval of indices where `r = 1`.
A **0-run** is a maximal interval of indices where `r = 0`.
"Maximal" means the run cannot be enlarged left or right without changing the value.

## 2. Base runs

The base 1-runs are:

    [0, 4],   [6, 6],   [8, 10].

The base 0-runs that follow are:

    [5, 5],   [7, 7],   [11, 13].

## 3. Formulas for all runs

For every **odd** `j ≥ 3` and each `ε ∈ {0, 1, 2}`, there is one 1-run

    [G_(j,ε),  G_(j,ε) + L_(j,ε) − 1],

with start and length:

| `ε` | Start `G_(j,ε)` | Length `L_(j,ε)` |
|---:|---|---|
| 0 | `(2 + 5 · 2^j) / 3` | `(2^(j−1) − 1) / 3` |
| 1 | `(2 + 8 · 2^j) / 3` | `(2^(j+1) − 1) / 3` |
| 2 | `(2 + 11 · 2^j) / 3` | `(5 · 2^j − 1) / 3` |

All these numbers are integers because `j` is odd, so `2^j ≡ 2 (mod 3)`.

The intervening 0-runs, in order after the first, second, and third 1-run of group `j`, have lengths

    (5 · 2^(j−1) + 1) / 3,     (2^j + 1) / 3,     (4 · 2^j + 1) / 3.

The complete list of 1-runs is:

- `[0, 4]`, `[6, 6]`, `[8, 10]`; and
- `[G_(j,ε), G_(j,ε) + L_(j,ε) − 1]` for every odd `j ≥ 3` and `ε = 0, 1, 2`.

Equivalently, the 1-run starts are `0, 6, 8` together with `G_(j,ε)` for odd `j ≥ 3`, `ε ∈ {0, 1, 2}`.

## 4. First runs

| `j` | `ε = 0` | `ε = 1` | `ε = 2` |
|---:|---|---|---|
| 3 | `[14, 14]` | `[22, 26]` | `[30, 42]` |
| 5 | `[54, 58]` | `[86, 106]` | `[118, 170]` |
| 7 | `[214, 234]` | `[342, 426]` | `[470, 682]` |
| 9 | `[854, 938]` | `[1366, 1706]` | `[1878, 2730]` |
| 11 | `[3414, 3754]` | `[5462, 6826]` | `[7510, 10922]` |
| 13 | `[13654, 15018]` | `[21846, 27306]` | `[30038, 43690]` |

These starts are the values `A_(j,ε)` used in the finite-game regime study:

    A_(j,0) = (2 + 5 · 2^j) / 3,
    A_(j,1) = (2 + 8 · 2^j) / 3,
    A_(j,2) = (2 + 11 · 2^j) / 3.

For example, `A_(5,1) = 86` and `A_(5,0) = 54`.

## 5. Proof idea: the doubling lemma

The proof is a short structural argument from the recurrence

    r(2t) = 1 − r(t),
    r(2t + 1) = 1 − max(r(t), r(t + 1))   for t ≥ 5.

**Doubling lemma.** If `[u, v]` is a maximal 0-run with `u ≥ 6`, then `[2u, 2v]` is a maximal 1-run.

**Why:**

- For every integer `q` in `[u, v]`, `r(q) = 0`, so `r(2q) = 1 − 0 = 1`.
- For every integer `q` with `u ≤ q < v`, both `q` and `q + 1` are in the 0-run, so `r(2q + 1) = 1 − max(0, 0) = 1`.
- At the right end, `v + 1` is in the next 1-run, so `r(2v + 1) = 1 − max(r(v), r(v + 1)) = 1 − 1 = 0`.
- At the left end, `u − 1` is in the previous 1-run, so `r(2u − 1) = 1 − max(r(u − 1), r(u)) = 1 − 1 = 0`.

So the doubled interval is exactly a maximal 1-run.

**Converse.** Every maximal 1-run `[p, q]` with `p ≥ 11` is the double of a maximal 0-run with start at least `6`.
If `p` were odd, then `r(p) = 1` would force both `p`'s half-indices to be in 0-runs, whose double would contain `p` and contradict maximality.
So `p = 2u` is even and `r(u) = 0`; the 0-run containing `u` doubles to `[p, q]`.

**Closing the induction.** The three 0-runs after the runs of group `j` double to the third run of group `j` and the first two runs of group `j + 2`:

    2(G_(j,0) + L_(j,0)) = G_(j,2),
    2(G_(j,1) + L_(j,1)) = G_(j+2,0),
    2(G_(j,2) + L_(j,2)) = G_(j+2,1),

and the right endpoints match.
The base runs and gaps are checked directly.
Induction then generates exactly the claimed list.

## 6. Numerical support (not a proof)

The original manuscript reports:

- the recursion matches the recurrence through `n = 10^7`; the `33` maximal 1-runs in that range have exactly the stated starts, lengths, and gaps (`src/large_scale_checks.py`);
- the recursion was checked against the exact solver through `n = 20000`, independently of the induction.

These checks support the proof; the proof itself is the doubling argument plus induction.

## 7. What this is not

- It is **not** a statement about starting positions in finite games `D(k, 1)`.
- It is **not** a closed form for `r(n)` at a single arbitrary `n`; it describes complete runs.
- It is **not** a proof of the finite-game template or the endpoint law.
- It is **not** required for the simplified Theorem C proof.

## 8. Source

- Original theorem and proof: `paper/theorems/theorem_C.tex`, Section "Theorem C: universal rows and the infinite regime hierarchy", Corollary "Run hierarchy".
- Large-scale check script: `src/large_scale_checks.py`.
- Simplified recurrence proof: [../THEOREM_C.md](../THEOREM_C.md).
