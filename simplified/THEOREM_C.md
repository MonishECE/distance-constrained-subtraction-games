# Theorem C: The Universal Row Recurrence

**Status:** Proved symbolically from the rules of the game.
**Share of the simplified research explanation:** about 30%.
**Prerequisites:** [THEOREM_A.md](THEOREM_A.md) (interval formula and induction), [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md), Sections 4, 5, 8, and 10.
**Primary source:** `paper/theorems/theorem_C.tex`, universal row theorem and recurrence.
**Moved to supplementary material:** the run hierarchy formulas, the 10,323 fixed-parameter certificates, the arithmetic collapse classification, and the additional collapse certificates. See [supplementary/README.md](supplementary/README.md).

---

## 1. Research question

Remove the upper bound `k` from the game.
In the **universal game** `D(∞, 1)`, a move may remove any integer `r` with `1 ≤ r ≤ n`.
After a previous removal `s`, the next removal `r` must satisfy `|r − s| > 1`.

For each heap size `n`, let `Q_n` be the set of previous removals `s ≥ 1` for which the state `(n, s)` is losing.
Define the binary row indicator

    r(n) = 1 if Q_n is not empty, and r(n) = 0 if Q_n is empty.

The questions are:

1. What is the exact shape of `Q_n` for `n ≥ 5`?
2. Can `r(n)` be computed from smaller indices by a simple rule?
   In particular, what are `r(2t)` and `r(2t + 1)` in terms of `r(t)` and its neighbors?
3. Which base values are needed, and for which `t` does the rule hold?
4. Does `r(n) = 1` mean that heap `n` is a losing starting position?
   (Answer: no. This guide explains the difference carefully.)

## 2. Required background

You need:

- the row `Q_n` and P/N outcomes from [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md);
- the interval formula from Theorem A1 and its proof method;
- strong induction;
- binary arithmetic: `1 − x` flips a bit, and `max` of two bits is `1` unless both are `0`;
- the universal game definition `D(∞, 1)`.

## 3. Definitions of every variable

| Symbol | Meaning |
|---|---|
| `n` | Heap size; integer `n ≥ 0`. |
| `s` | Previous removal; positive integer. |
| `r` | A removal; integer with `1 ≤ r ≤ n`. |
| `(n, s)` | State with heap `n` and previous removal `s`. |
| P, N | Losing, winning for the player about to move. |
| `Q_n` | `{ s ≥ 1 : (n, s) is P }` in the universal game `D(∞, 1)`. |
| `A_n` | `{ r : 1 ≤ r ≤ n and r is in Q_(n − r) }`. |
| `r(n)` | Binary indicator: `1` if `Q_n` is not empty, `0` if `Q_n` is empty. |
| `t` | Half-index used in the recurrence; integer `t ≥ 5`. We use `t` instead of the letter `m` to avoid a clash with the game's distance parameter `m`. |
| `[a, b]` | Integer interval `{a, a + 1, ..., b}`; empty if `a > b`. |

## 4. Main theorem

### Theorem C: Universal row theorem and even-odd recurrence

In the universal game `D(∞, 1)`:

1. For every `n ≥ 5`,

       Q_n = [n − 1, n + 1]   if r(n) = 1,
       Q_n = ∅               if r(n) = 0.

2. The base values are

       r(0), r(1), ..., r(9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1.

3. For every integer `t ≥ 5`,

       r(2t)     = 1 − r(t),
       r(2t + 1) = 1 − max(r(t), r(t + 1)).

The restriction `t ≥ 5` is needed.
At `t = 4`, both formulas fail:

    r(8) = 1, but 1 − r(4) = 1 − 1 = 0;
    r(9) = 1, but 1 − max(r(4), r(5)) = 1 − max(1, 0) = 0.

The base values `r(0), ..., r(9)` are part of the theorem.
The recurrence alone does not determine the sequence without them.

### Lemma C0: Connection to finite games

Let `Q_n^(k)` be the row of the finite game `D(k, 1)` and let `Q_n` be the universal row.
For every `0 ≤ n ≤ k`,

    Q_n^(k) = Q_n ∩ {1, ..., k},

and the starting outcome of `n` in `D(k, 1)` equals the starting outcome of `n` in `D(∞, 1)`.

In particular, for `1 ≤ n ≤ k` the start `n` is N, and start `0` is P.

This lemma explains why universal rows matter for finite games.
It does not say that the two games agree for `n > k`.
They do not: in `D(5, 1)`, the start `6` is P, but in the universal game the start `6` is N because the first player can remove all `6` counters.

## 5. Beginner-friendly explanation

Start with the universal game.
From heap `n`, the first player could remove all `n` counters.
That move is always available from an unrestricted start, so the unrestricted start `n ≥ 1` is always winning (N).
That is why `r(n)` cannot be the starting outcome: the starting game is too simple in the universal case.

The row indicator `r(n)` asks a different question:
**Is there some previous removal `s` that makes the state `(n, s)` losing?**

To answer that, look at the moves that reach a P-state, the set `A_n`.

1. **Taking the whole heap is always a P-reaching move.**
   The removal `r = n` leaves `(0, n)`, which has no moves and is P.
   So `n` is always in `A_n`.

2. **Which other removals can reach a P-state?**
   If the child heap `j = n − r` is at least `5`, Theorem C (which we are proving) says its row is `[j − 1, j + 1]` when it is nonempty.
   So `r` is in `Q_(n − r)` only when

       |r − (n − r)| ≤ 1.

   With `j = n − r`, this is `|2r − n| ≤ 1`.
   The only candidates are the middle values next to `n/2`:
   `r = t` when `n = 2t`, and `r = t` or `r = t + 1` when `n = 2t + 1`.
   All other child heaps are either `0` (already counted by `r = n`) or small (`1, 2, 3, 4`), and the small rows cannot contain large removals such as `r ≥ 6`.

3. **Now decide whether the row is empty or not.**
   The row `Q_n` exists when every P-reaching removal can be blocked at once, that is, when all elements of `A_n` lie within `2` of each other.
   If `A_n = {n}` only, the row is `[n − 1, n + 1]`, so `r(n) = 1`.
   If a midpoint joins `n`, the midpoint and `n` differ by at least `t ≥ 5`, which is more than `2`, so no single `s` can be within distance `1` of both.
   Then the row is empty, so `r(n) = 0`.

4. **Even case `n = 2t`.**
   There is one candidate midpoint `r = t`, and it is in `A_n` exactly when `r(t) = 1`.
   - If `r(t) = 0`: the midpoint is missing, `A_n = {2t}`, row nonempty, `r(2t) = 1`.
   - If `r(t) = 1`: the midpoint joins `2t`, row empty, `r(2t) = 0`.
   So `r(2t) = 1 − r(t)`.

5. **Odd case `n = 2t + 1`.**
   There are two candidate midpoints, `t` and `t + 1`.
   - `t` is in `A_n` exactly when `r(t + 1) = 1`.
   - `t + 1` is in `A_n` exactly when `r(t) = 1`.
   The row is nonempty only when neither midpoint joins, which means `r(t) = 0` and `r(t + 1) = 0`.
   That condition is exactly `max(r(t), r(t + 1)) = 0`.
   So `r(2t + 1) = 1 − max(r(t), r(t + 1))`.

6. **Why `t ≥ 5`?**
   The calculation assumed that every child row from `5` upward has the shape `[j − 1, j + 1]` or is empty.
   The smallest base child is `5`, so the first step that can use it is `n = 10 = 2 · 5` (even) and `n = 11 = 2 · 5 + 1` (odd).
   Smaller indices need the base rows `Q_0, ..., Q_9` directly.
   At `t = 4`, the midpoint `4` is not in the proved range of the shape, and both formulas indeed fail.

The theorem is a self-similar rule.
To find `r(n)`, look at the bits near `n/2`.
Those bits look at bits near `n/4`, and so on.
The base values at `0, ..., 9` stop the process.

## 6. Base rows and first steps

The base rows are computed directly from the definitions.
The complete table is checked by `simplified/verify_examples.py` as example EX-C1.

| `n` | `A_n` | `Q_n` | `r(n)` | Start `n` in universal game |
|---:|---|---|---:|---|
| 0 | `∅` | `{1, 2, 3, ...}` | 1 | P |
| 1 | `{1}` | `{1, 2}` | 1 | N |
| 2 | `{1, 2}` | `{1, 2}` | 1 | N |
| 3 | `{1, 2, 3}` | `{2}` | 1 | N |
| 4 | `{2, 4}` | `{3}` | 1 | N |
| 5 | `{2, 5}` | `∅` | 0 | N |
| 6 | `{6}` | `{5, 6, 7}` | 1 | N |
| 7 | `{3, 7}` | `∅` | 0 | N |
| 8 | `{8}` | `{7, 8, 9}` | 1 | N |
| 9 | `{9}` | `{8, 9, 10}` | 1 | N |

Let us compute `Q_5` as an example.
From the earlier rows, `A_5 = {2, 5}`.
The state `(5, s)` is P only if `|2 − s| ≤ 1` and `|5 − s| ≤ 1`.
The first condition gives `s in {1, 2, 3}`, the second gives `s in {4, 5, 6}`.
The intersection is empty, so `Q_5 = ∅`.
Thus `r(5) = 0`.

Now use the recurrence from `t = 5` onward:

| `t` | `r(t)` | `r(t + 1)` | `r(2t) = 1 − r(t)` | `r(2t + 1) = 1 − max(r(t), r(t + 1))` |
|---:|---:|---:|---:|---:|
| 5 | 0 | 1 | 1 | 0 |
| 6 | 1 | 0 | 0 | 0 |
| 7 | 0 | 1 | 1 | 0 |
| 8 | 1 | 1 | 0 | 0 |
| 9 | 1 | 1 | 0 | 0 |
| 10 | 1 | 0 | 0 | 0 |
| 11 | 0 | 0 | 1 | 1 |
| 12 | 0 | 0 | 1 | 1 |
| 13 | 0 | 1 | 1 | 0 |
| 14 | 1 | 0 | 0 | 0 |
| 15 | 0 | 0 | 1 | 1 |

So the sequence `r(0), r(1), ..., r(42)` is

    1111101011 1000100000 0001111100 0111111111 111

or, as a list by index:

| `n` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r(n)` | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |

| `n` | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r(n)` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| `n` | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r(n)` | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 |

The maximal runs of `1`s through `170` are

    [0, 4], [6, 6], [8, 10], [14, 14], [22, 26],
    [30, 42], [54, 58], [86, 106], [118, 170].

The supplementary run hierarchy describes all of them with formulas.
The recurrence in this guide is the engine behind that description.

![Universal row indicator runs](figures/universal_runs.svg)

## 7. Rigorous proof

We prove several lemmas first.
The proof uses strong induction on `n`.
The induction statement is:

> **P(n):** The shape claim holds for `Q_n`, and when `n ≥ 10`, the even or odd recurrence holds for `n`.

The base cases are `n = 5, ..., 9`.
The induction step covers `n ≥ 10`.

### Lemma C1: Universal interval formula

**Statement.**
In `D(∞, 1)`, let `Q_n = {s ≥ 1 : (n, s) is P}` and `A_n = {r : 1 ≤ r ≤ n and r is in Q_(n − r)}`.

1. `A_0 = ∅` and `Q_0 = {1, 2, 3, ...}`.
2. For every `n ≥ 1`, `A_n` is finite, nonempty, and contains `n`.
3. For every `n ≥ 1`,

       Q_n = [ max(1, max A_n − 1), min A_n + 1 ] ∩ Z.

   This is an empty set or a set of at most `3` consecutive positive integers.

**Proof.**
Part 1: For `n = 0`, there is no legal removal, so `A_0 = ∅`.
Every state `(0, s)` has no legal move and is therefore P, so `Q_0` is the set of all positive integers.

Part 2: Fix `n ≥ 1`.
The set `A_n` is a subset of `{1, ..., n}`, so it is finite.
Take `r = n`.
Then `n − r = 0`, and `r = n` is in `Q_0 = {1, 2, 3, ...}`.
So `n` is in `A_n`.
Hence `A_n` is nonempty and `max A_n`, `min A_n` exist.

Part 3: As in the proof of Theorem A1, a legal move `r` from `(n, s)` reaches a P-state exactly when `r in A_n` and `|r − s| > 1`.
Thus `(n, s)` is P exactly when `|r − s| ≤ 1` for every `r in A_n`.
For fixed `r`, this means `r − 1 ≤ s ≤ r + 1`.
Intersecting over all `r in A_n` gives

    max A_n − 1 ≤ s ≤ min A_n + 1.

Because `s` must be a positive integer, we clip the left end to `1`.
The right end `min A_n + 1` is already a positive integer, so no clipping is needed there.
That gives the displayed interval.

The number of integers in `[max(1, max A_n − 1), min A_n + 1]` is at most

    (min A_n + 1) − (max A_n − 1) + 1 = 2 − (max A_n − min A_n) + 1 ≤ 3,

since `max A_n ≥ min A_n`.
So the row is empty or has at most `3` consecutive entries. ∎

### Lemma C2: Finite-game restriction

**Statement.**
For `0 ≤ n ≤ k`:

    Q_n^(k) = Q_n ∩ {1, ..., k},

where `Q_n^(k)` is the row of `D(k, 1)` and `Q_n` is the universal row.
Also the starting outcome of `n` is the same in both games.

**Proof.**
Use induction on `n` from `0` to `k`.

Base `n = 0`:
`Q_0^(k) = {1, ..., k}` and `Q_0 = {1, 2, ...}`, so `Q_0^(k) = Q_0 ∩ {1, ..., k}`.
Both starts `0` are P.

Step: Assume the claim for all smaller indices.
Fix `1 ≤ n ≤ k`.
The legal first removals in both games are exactly `r = 1, ..., n`, because `min(k, n) = n`.
For each such `r`, the index `n − r` is smaller than `n` and at most `k`.
By the induction hypothesis,

    r is in Q_(n − r)^(k)  ⇔  r is in Q_(n − r) ∩ {1, ..., k}  ⇔  r is in Q_(n − r),

because `r ≤ n ≤ k`.
So the finite and universal sets `A_n` are equal.
Therefore the starting outcomes (P iff `A_n = ∅`) are equal.

For the row, apply the interval formula in the finite game and clip to `1, ..., k`:

    Q_n^(k) = [max(1, max A_n − 1), min(k, min A_n + 1)] ∩ Z
            = [max(1, max A_n − 1), min A_n + 1] ∩ {1, ..., k}
            = Q_n ∩ {1, ..., k}.

This completes the induction. ∎

### Lemma C3: Base rows `n = 0, ..., 9`

**Statement.**
The rows and indicators are:

    Q_0 = {1, 2, 3, ...},
    Q_1 = Q_2 = {1, 2},
    Q_3 = {2},
    Q_4 = {3},
    Q_5 = ∅,
    Q_6 = {5, 6, 7},
    Q_7 = ∅,
    Q_8 = {7, 8, 9},
    Q_9 = {8, 9, 10},

and

    r(0), ..., r(9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1.

**Proof.**
Compute `A_n = {r in 1..n : r in Q_(n − r)}` directly and then use Lemma C1.

- `n = 0`: `Q_0 = {1, 2, ...}`.
- `n = 1`: `A_1 = {1}` because `1 in Q_0`. `Q_1 = [1, 2]`.
- `n = 2`: `A_2 = {1, 2}` because `1 in Q_1`, `2 in Q_0`. `Q_2 = [1, 2]`.
- `n = 3`: `A_3 = {1, 2, 3}` because `1 in Q_2`, `2 in Q_1`, `3 in Q_0`.
  `Q_3 = [max(1, 3 − 1), min A_3 + 1] = [2, 2] = {2}`.
- `n = 4`: `A_4 = {2, 4}` because `1 not in Q_3`, `2 in Q_2`, `3 not in Q_1`, `4 in Q_0`.
  `Q_4 = [max(1, 4 − 1), min A_4 + 1] = [3, 3] = {3}`.
- `n = 5`: `A_5 = {2, 5}` because `1 not in Q_4`, `2 in Q_3`, `3, 4 not in Q_2, Q_1`, `5 in Q_0`.
  `Q_5 = [max(1, 5 − 1), 2 + 1] = [4, 3] = ∅`.
- `n = 6`: `A_6 = {6}` because `1, 2, 3, 4, 5` are not in `Q_5, Q_4, Q_3, Q_2, Q_1` respectively, and `6 in Q_0`.
  `Q_6 = [6 − 1, 6 + 1] = [5, 7]`.
- `n = 7`: `A_7 = {3, 7}` because `3 in Q_4`, `7 in Q_0`, and the other candidates fail.
  `Q_7 = [max(1, 7 − 1), 3 + 1] = [6, 4] = ∅`.
- `n = 8`: `A_8 = {8}` because `Q_7` is empty, no candidate `1, ..., 7` matches `Q_7, ..., Q_1`, and `8 in Q_0`.
  `Q_8 = [7, 9]`.
- `n = 9`: `A_9 = {9}` because the earlier rows do not supply a match, and `9 in Q_0`.
  `Q_9 = [8, 10]`.

The indicators follow from emptiness of the rows.
This proves Lemma C3. ∎

### Lemma C4: Candidate removals for `n ≥ 10`

**Assumption.**
Assume the shape claim holds for every `j` with `5 ≤ j < n`:

    Q_j = [j − 1, j + 1] if r(j) = 1, and Q_j = ∅ if r(j) = 0.

**Statement.**
Let `n ≥ 10`.
Then

    A_n = {n} ∪ M_n,

where:

- if `n = 2t` is even, `M_n = {t}` when `r(t) = 1`, and `M_n = ∅` when `r(t) = 0`;
- if `n = 2t + 1` is odd, then `t in M_n` exactly when `r(t + 1) = 1`, and `t + 1 in M_n` exactly when `r(t) = 1`.

In particular, `M_n` is a subset of `{floor(n/2), ceil(n/2)}`, and `n` is always in `A_n`.

**Proof.**
First, `r = n` is in `A_n`, because `n in Q_0 = {1, 2, 3, ...}`.
Now take any `r` with `1 ≤ r ≤ n − 1`, and split into cases by the child heap `j = n − r`.

**Case A: `j = 0`.**
This is `r = n`, already counted.

**Case B: `1 ≤ j ≤ 4`.**
Then `r = n − j ≥ n − 4 ≥ 10 − 4 = 6`.
The small rows are:

    Q_1 = Q_2 = {1, 2},
    Q_3 = {2},
    Q_4 = {3}.

None of these rows contains any integer `r ≥ 6`.
So `r` is not in `Q_j`, and `r` is not in `A_n`.

**Case C: `5 ≤ j ≤ n − 1`.**
By the assumption, `Q_j` is `[j − 1, j + 1]` when `r(j) = 1`, and empty when `r(j) = 0`.
So

    r in Q_j  ⇔  r(j) = 1 and |r − j| ≤ 1.

Substitute `j = n − r`:

    |r − (n − r)| = |2r − n| ≤ 1.

If `n = 2t` is even, then `|2r − 2t| ≤ 1` forces `r = t`, because `r` is an integer.
Here `j = n − r = t`, so `r in Q_j` exactly when `r(t) = 1`.
Thus `M_n = {t}` if `r(t) = 1`, and `M_n = ∅` otherwise.

If `n = 2t + 1` is odd, then `|2r − 2t − 1| ≤ 1` means

    2t ≤ 2r ≤ 2t + 2,
    t ≤ r ≤ t + 1.

So `r = t` or `r = t + 1`.
For `r = t`, the child heap is `j = n − r = t + 1`, so `r in Q_j` exactly when `r(t + 1) = 1`.
For `r = t + 1`, the child heap is `j = n − r = t`, so `r in Q_j` exactly when `r(t) = 1`.

Combining all cases gives the statement. ∎

### Lemma C5: Even step

**Statement.**
Let `t ≥ 5`.
Then `n = 2t ≥ 10`, and the shape claim holds for `Q_(2t)`.
Moreover,

    Q_(2t) = [2t − 1, 2t + 1] and r(2t) = 1,    if r(t) = 0;
    Q_(2t) = ∅ and r(2t) = 0,                   if r(t) = 1.

Thus `r(2t) = 1 − r(t)`.

**Proof.**
Apply Lemma C4 with `n = 2t`.

The candidate set `M` is either `∅` (when `r(t) = 0`) or `{t}` (when `r(t) = 1`).
Always `2t in A_(2t)`.

If `r(t) = 0`: `A_(2t) = {2t}`.
By Lemma C1,

    Q_(2t) = [max(1, 2t − 1), 2t + 1] = [2t − 1, 2t + 1],

because `2t − 1 ≥ 9 > 1`.
This row is not empty, so `r(2t) = 1`.

If `r(t) = 1`: `A_(2t) = {t, 2t}`.
The two elements differ by `t ≥ 5 > 2`.
By Lemma C1, the row interval is

    [max(1, 2t − 1), t + 1].

Its left endpoint is `2t − 1`.
Since `t ≥ 5`, we have `2t − 1 ≥ t + 4 > t + 1`.
So the lower endpoint is greater than the upper endpoint, and the row is empty.
Hence `r(2t) = 0`.

In both cases `r(2t) = 1 − r(t)`, and the shape claim holds.
This proves Lemma C5. ∎

### Lemma C6: Odd step

**Statement.**
Let `t ≥ 5`.
Then `n = 2t + 1 ≥ 11`, and the shape claim holds for `Q_(2t + 1)`.
Moreover,

    Q_(2t + 1) = [2t, 2t + 2] and r(2t + 1) = 1,   if r(t) = r(t + 1) = 0;
    Q_(2t + 1) = ∅ and r(2t + 1) = 0,              otherwise.

Thus `r(2t + 1) = 1 − max(r(t), r(t + 1))`.

**Proof.**
Apply Lemma C4 with `n = 2t + 1`.
Always `2t + 1 in A_n`.

Let `E` be the set of extra candidates:

- `t` is in `E` exactly when `r(t + 1) = 1`;
- `t + 1` is in `E` exactly when `r(t) = 1`.

So `E` is empty exactly when both `r(t) = 0` and `r(t + 1) = 0`.

**If both bits are zero:** `E = ∅`, so `A_n = {2t + 1}`.
By Lemma C1,

    Q_n = [max(1, 2t), 2t + 2] = [2t, 2t + 2],

because `2t ≥ 10 > 1`.
This row is nonempty, so `r(n) = 1`.

**Otherwise:** `E` is not empty.
Let us check the gap between the smallest and largest elements of `A_n = {2t + 1} ∪ E` in each possible case.

- Only `t` is in `E` (so `r(t + 1) = 1`, `r(t) = 0`):
  `min A_n = t`, `max A_n = 2t + 1`, gap `= t + 1 ≥ 6 > 2`.
- Only `t + 1` is in `E` (so `r(t) = 1`, `r(t + 1) = 0`):
  `min A_n = t + 1`, `max A_n = 2t + 1`, gap `= t ≥ 5 > 2`.
- Both `t` and `t + 1` are in `E`:
  `min A_n = t`, `max A_n = 2t + 1`, gap `= t + 1 ≥ 6 > 2`.

In every case with `E ≠ ∅`, we have

    max A_n − min A_n ≥ t ≥ 5 > 2.

By Lemma C1, the row is the interval

    [max(1, max A_n − 1), min A_n + 1].

The left endpoint is `max A_n − 1 ≥ min A_n + 1`? Let us check:
`max A_n − 1 − (min A_n + 1) = (max A_n − min A_n) − 2 ≥ 5 − 2 = 3 > 0`.
So the left endpoint is strictly larger than the upper endpoint.
The row is empty, and `r(n) = 0`.

In both cases, `r(2t + 1) = 1` exactly when `max(r(t), r(t + 1)) = 0`, which is

    r(2t + 1) = 1 − max(r(t), r(t + 1)).

The shape claim holds. This proves Lemma C6. ∎

### Proof of Theorem C

Use strong induction on `n ≥ 5`.

**Base cases: `n = 5, 6, 7, 8, 9`.**
Lemma C3 gives the exact rows and values:

- `Q_5 = ∅`, `Q_6 = [5, 7]`, `Q_7 = ∅`, `Q_8 = [7, 9]`, `Q_9 = [8, 10]`;
- `r(5), ..., r(9) = 0, 1, 0, 1, 1`.

Each row has the claimed shape `[n − 1, n + 1]` or `∅`.
The recurrence is not required for these `n`, because its hypothesis is `t ≥ 5`, which first produces `n = 10` and `n = 11`.

**Induction step: `n ≥ 10`.**
Assume that for every `j` with `5 ≤ j < n`, the row `Q_j` has the claimed shape.
Write `n = 2t` if `n` is even, or `n = 2t + 1` if `n` is odd.
Because `n ≥ 10`,

- for even `n = 2t`, we have `t = n / 2 ≥ 5`;
- for odd `n = 2t + 1`, we have `t = (n − 1) / 2 ≥ 5` when `n ≥ 11`; the smallest odd `n ≥ 10` is `11`.

The indices `t` and `t + 1` are at least `5` and smaller than `n`:

- if `n = 2t`, then `t < n`;
- if `n = 2t + 1`, then `t + 1 = (n + 1) / 2 < n` because `n ≥ 11`.

So the induction hypothesis applies to the rows at `t` and `t + 1`, and Lemma C5 or Lemma C6 gives the shape of `Q_n` and the required recurrence for `r(n)`.

The base values for `r(0), r(1), ..., r(9)` come from Lemma C3.
Combining the base cases and the induction step proves both the shape claim for all `n ≥ 5` and the recurrence for all `t ≥ 5`. ∎

### Remark: sharpness of `t ≥ 5`

The recurrence fails at `t = 4` in both parities:

- `r(8) = 1`, but `1 − r(4) = 0`;
- `r(9) = 1`, but `1 − max(r(4), r(5)) = 1 − max(1, 0) = 0`.

The reason is that Lemma C4 needs the child rows `Q_j` for `j ≥ 5` to have the shape `[j − 1, j + 1]` or be empty.
For `n = 8` or `n = 9`, the midpoint children have indices `4` and `5`; `Q_4 = {3}` does not have the shape `[3, 5]`.
So the restriction `t ≥ 5` is not an artifact of the proof.
It is the exact starting point where the induction can work.

## 8. Universal row indicator vs starting-position outcomes

This is the most important interpretation point in Theorem C.

### What `r(n)` means

`r(n) = 1` means:

> There exists at least one previous removal `s ≥ 1` such that the state `(n, s)` is P.

`r(n) = 0` means:

> For every previous removal `s ≥ 1`, the state `(n, s)` is N.

### What `r(n)` does not mean

`r(n)` does **not** say whether the unrestricted starting heap `n` is P or N.

The unrestricted start has a different rule.
From heap `n ≥ 1`, the first player may remove all `n` counters.
The resulting state is `(0, n)`, which has no legal move and is P for the opponent.
So the unrestricted start `n ≥ 1` is always N in the universal game.
Only start `0` is P.

In a finite game `D(k, 1)`, the first player can remove all `n` counters only when `n ≤ k`.
So for `1 ≤ n ≤ k`, the start `n` is N.
For `n > k`, the start can be P or N.
For example:

- In `D(5, 1)`, the starts `0, 6, 12, 18, ...` are P.
- In `D(58, 1)`, the starts with `n mod 204 in {0, 86, 145}` are P (Theorem B).

### A table of examples

| `n` | `r(n)` | Universal start | Start in `D(58,1)` | Start in `D(5,1)` |
|---:|---:|---|---|---|
| 0 | 1 | P | P | P |
| 1 | 1 | N | N | N |
| 5 | 0 | N | N | N |
| 6 | 1 | N | N | P |
| 54 | 1 | N | N | not needed |
| 86 | 1 | N | P | not needed |
| 145 | 1 | N | P | not needed |

Read the row `n = 1`: `r(1) = 1`, but start `1` is N in both the universal game and `D(58, 1)`.
Read the row `n = 86`: `r(86) = 1`, and start `86` is P in `D(58, 1)`, but start `86` is still N in the universal game.
The value `r(n)` alone does not decide any starting outcome.

![Indicator versus starting outcomes](figures/indicator_vs_starts.svg)

### Where the confusion came from

An early internal verification note (`VERIFICATION_FINDINGS.md` in the original repository) compared `r(1) = 1` with the finite-game template `T(k, A)` at `n = 1`, saw that the template predicts N, and called this a mismatch.
That comparison is not valid.
The template is a statement about **starting-position outcomes of a finite game** with large `k`.
The value `r(n)` is a **universal row indicator**.
They are different functions with different definitions.

No theorem in the original repository is refuted by this.
The universal row theorem and recurrence concern `r(n)` and `Q_n`.
The finite-game templates concern starting outcomes of `D(k, 1)` for specific `(k, A)` pairs and are proved by finite certificates and hypotheses such as Theorem B.
The simplified package keeps the two concepts separate.

### How they are related

The values of `A` that appear in the supplementary finite-game templates are starts of long `1`-runs of `r(n)`:

    14, 22, 30, 54, 86, 118, 214, ...

For example, `86` is the start of the `1`-run `[86, 106]` of `r`.
The template for `A = 86` is true for `k = 58, ..., 78` (Theorem B).
But this connection is a research result that must be proved.
It is not an identity between `r(n)` and the starting outcome.
The recurrence alone does not prove any finite-game template.

## 9. Why the result matters

1. **It is a complete, self-contained description of the universal row indicator.**
   With ten base values and two lines of binary arithmetic, you can compute `r(n)` for every `n ≥ 0`.
   No search over states is needed for the indicator.

2. **It explains the self-similar block structure.**
   The recurrence maps small indices to large indices by doubling.
   It shows why long runs of `0`s and `1`s appear and why their lengths follow a doubling pattern.
   The full run hierarchy in the supplementary material builds on this theorem.

3. **It shows how a finite-state-like rule can be proved by strong induction.**
   The proof splits the heap size by parity and reduces every case to one or two smaller indices.
   It is a good model for a rigorous induction with several base cases.

4. **It supports the original finite-game research.**
   The run-start values from `r(n)` appear in the original regime hierarchy and in the empirical templates.
   The recurrence gives an exact way to compute those values and check them independently.

5. **It is easy to check computationally.**
   The original repository checks the recurrence against the exact universal solver through `n = 20,000`, and checks the run formulas through `n = 10^7`.
   The simplified verifier checks the recurrence against its own direct solver through the range in `verify_examples.py`.
   These are supporting checks; the proof is the strong induction above.

## 10. Limitations

- The theorem is only for the universal game `D(∞, 1)`.
  It does not describe rows of `D(k, 1)` for `n > k`.
- The recurrence holds only for `t ≥ 5`.
  Values `0, ..., 9` are given as base data.
- The theorem describes the binary indicator `r(n)` and the row shape; it does not give a closed-form expression for `r(n)` without recursion.
  The supplementary run hierarchy gives closed forms for the maximal `1`-run starts and lengths, but that is a separate, longer result.
- The theorem does not prove that `r(n) = 1` means a P starting position.
  It never claims that. Starting positions are discussed separately.
- The theorem does not prove the finite-game template `T(k, A)` for arbitrary `k`.
  The supplementary 10,323 fixed-parameter certificates prove certain fixed pairs; the uniform statement is open.
- The theorem does not prove the endpoint laws or the Silver/Gold claims.
  Those are conjectures or unproved claims and are excluded from the main scope.
- The original manuscript states the recurrence with the letter `m` for the half-index.
  This guide uses `t` to avoid confusion with the distance parameter `m`.
  The mathematical statement is unchanged.

## 11. Worked examples in this package

- **EX-C1:** base rows and `A_n` for `n = 0, ..., 9`.
- **EX-C2:** recurrence table for `t = 5, ..., 15`, and `r(0..42)`.
- **EX-C3:** truth tables for the even and odd recurrences.
- **EX-C4:** boundary failure at `t = 4` and success at `t = 5`.
- **EX-C5:** maximal `1`-runs and `0`-runs through `170`; connection to the supplementary formulas.
- **EX-C6:** indicator `r(n)` vs starting outcomes for selected `n`.

All are in [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) and are checked by `simplified/verify_examples.py`.

## 12. Practice questions

Full questions and answers are in [PRACTICE_QUESTIONS.md](PRACTICE_QUESTIONS.md), Part D.
Short version:

1. Compute `r(11)` from `r(5)` and `r(6)`.
   (Answer: `1 − max(0, 1) = 0`.)
2. Compute `r(14)` from the recurrence.
   (Answer: `14 = 2 · 7`, so `r(14) = 1 − r(7) = 1 − 0 = 1`.)
3. Compute `r(22)` and `r(23)`.
   (Answer: `t = 11`, `r(11) = r(12) = 0`, so both `r(22)` and `r(23)` are `1`.)
4. Why does the recurrence fail at `t = 4`?
   (Answer: `Q_4 = {3}` is not of the form `[3, 5]`, so the child row used at the midpoint is an exception. Direct values give `r(8) = r(9) = 1`.)
5. Is `r(6) = 1` the same as saying the start `6` is P?
   (Answer: no. In the universal game start `6` is N. In `D(58,1)` start `6` is N. In `D(5,1)` start `6` is P. The start outcome depends on `k`.)

## 13. Verification

Run from the repository root:

```sh
python simplified/verify_examples.py
```

It computes the universal rows with its own direct set solver, checks the base rows and base indicator values, checks the recurrence for every `t` in its range, checks the exact shape for every `n` in its range, checks the failure at `t = 4`, and checks the separation between `r(n)` and starting outcomes.
See [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) for the actual commands and results.

Original repository checks:

- `src/large_scale_checks.py` checks the recurrence against the solver through `n = 20,000` and the closed-form run hierarchy through `n = 10^7`.
- `tests/test_game_solvers.py` checks `universal_recursion(300)` against the fast solver and checks the first run starts.
- `paper/theorems/theorem_C.tex` contains the complete original proof and the run hierarchy proof.

## 14. Supplementary and excluded material

The following items are **not** part of the simplified Theorem C statement:

- the infinite run hierarchy formulas (proved; moved to [supplementary/RUN_HIERARCHY.md](supplementary/RUN_HIERARCHY.md));
- the 10,323 fixed-parameter regime certificates (computer-assisted; moved to [supplementary/REGIME_CERTIFICATES.md](supplementary/REGIME_CERTIFICATES.md));
- the arithmetic classifications and collapse certificates (moved to [supplementary/ADVANCED_RESULTS.md](supplementary/ADVANCED_RESULTS.md));
- the upper endpoint laws, Silver claim, and Gold claim (unproved/conjectural; excluded; see [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md)).

The main proof of Theorem C uses none of these items.
