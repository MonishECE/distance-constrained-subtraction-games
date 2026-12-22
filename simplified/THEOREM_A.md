# Theorem A: Exact Row Structure and Eventual Periodicity

**Status:** Proved symbolically from the rules of the game.
**Share of the simplified research explanation:** about 50%.
**Prerequisites:** [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md), Sections 2–8.
**Primary source:** `paper/theorems/theorem_A.tex` in the original repository.

---

## 1. Research question

Fix integers `k ≥ 1` and `m ≥ 0`.
Consider the game `D(k, m)`.

For each heap size `n`, let `Q_n` be the set of previous removals `s` for which the state `(n, s)` is losing for the player about to move.

The questions are:

1. What shape can the row `Q_n` have?
   Must it always be empty, full, or one block of consecutive integers?
2. How does `Q_n` depend on earlier rows?
3. Does the sequence of rows eventually repeat?
   Does the sequence of starting outcomes eventually repeat?

Theorem A answers all three questions for every fixed `k ≥ 1` and `m ≥ 0`.

## 2. Required background

You need these ideas from [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md):

- states `(n, s)` and the P/N outcome rule;
- the row `Q_n` and the P-reaching removal set `A_n`;
- intervals `[a, b] ∩ Z`, intersections, and clipping;
- the absolute-value inequality `|r − s| ≤ m`;
- finite sets, deterministic rules, and the pigeonhole principle;
- induction.

No calculus and no Sprague–Grundy theory are needed for the proof.

## 3. Definitions of every variable

| Symbol | Meaning |
|---|---|
| `k` | Maximum number of counters a move may remove; integer, `k ≥ 1`. |
| `m` | Distance parameter; integer, `m ≥ 0`. A move `r` after `s` needs `|r − s| > m`. |
| `n` | Number of counters in the heap; integer, `n ≥ 0`. |
| `s` | Previous removal; integer, `1 ≤ s ≤ k`. |
| `r` | Current removal; integer, `1 ≤ r ≤ min(k, n)`. |
| `(n, s)` | State with heap `n` and previous removal `s`. |
| P-position | A position where the player about to move loses. |
| N-position | A position where the player about to move wins. |
| `Q_n` | `{ s in {1, ..., k} : (n, s) is P }`. This is the row for heap `n`. |
| `A_n` | `{ r : 1 ≤ r ≤ min(k, n) and r is in Q_(n − r) }`. These removals reach a P-state. |
| `max A_n`, `min A_n` | Largest and smallest elements of `A_n`, when `A_n` is not empty. |
| `[a, b] ∩ Z` | The integers from `a` to `b`, inclusive. It is empty when `a > b`. |
| Full row | `Q_n = {1, ..., k}`. |
| Empty row | `Q_n = ∅`. |
| `t`, `p` | Start of a repeated pattern and its period. |

## 4. Main results

### Theorem A1: Exact interval classification

For every `n ≥ 0`, the row `Q_n` is empty, full, or one interval of consecutive integers.

More exactly:

- If `A_n = ∅`, then `Q_n = {1, ..., k}` (full row).
- If `A_n ≠ ∅`, then

      Q_n = [ max(1, max A_n − m), min(k, min A_n + m) ] ∩ Z.

  If the lower endpoint is larger than the upper endpoint, then `Q_n = ∅`.

Every non-full row `Q_n` has at most `2m + 1` entries.

### Lemma A2: Finite-memory recurrence

Fix `k` and `m`.
For every `n ≥ k`, the set `A_n` is

    A_n = { r in {1, ..., k} : r is in Q_(n − r) },

and it depends only on the `k` rows `Q_(n − 1), ..., Q_(n − k)`.
Then `Q_n` is determined by `A_n` through Theorem A1.
So the rule

    (Q_(n − k), ..., Q_(n − 1)) ↦ Q_n

is deterministic for every `n ≥ k`.

### Theorem A3: Eventual periodicity

Fix `k ≥ 1` and `m ≥ 0`.
The row sequence `(Q_n)_(n ≥ 0)` is eventually periodic.

The unrestricted starting-position P/N sequence is also eventually periodic.

More precisely:

- There are at most `2^(k²)` different windows `W_n = (Q_n, ..., Q_(n + k − 1))`.
- If `W_i = W_j` with `i < j`, then `p = j − i` is a period of the rows from `n = i`.
- The starting outcomes then repeat with period `p` for every `n ≥ i + k`.

### Corollary A4: Special case `m = 1`

If `m = 1`, every non-full row `Q_n` has at most `3` entries.
Such a row is empty, or it is one interval of one, two, or three consecutive integers.

### Remark A5: "Eventually" is needed

Take `k = 1`, `m = 0`.
Only the removal `1` is allowed.
After a move of `1`, another move of `1` is forbidden because `|1 − 1| = 0` is not greater than `0`.
So the player who faces a heap after a removal of `1` has no legal move.

The starting outcomes are

    n:      0  1  2  3  4 ...
    start:  P  N  N  N  N ...

The starting sequence has period `1` from `n = 1`, but not from `n = 0`.
This is why Theorem A says *eventually periodic*, not *periodic from the start*.

## 5. Beginner-friendly explanation

Imagine that you are the player who is about to move from the state `(n, s)`.

First, ignore the value of `s`.
Ask: which removals `r` would win if they were legal?
A removal `r` wins exactly when it leaves a P-position to the opponent.
The new state is `(n − r, r)`.
It is P exactly when `r` belongs to the row `Q_(n − r)`.
So the winning removals are exactly the set `A_n`.

Now add the previous-move rule.
If the last move was `s`, then a removal `r` is legal only when `|r − s| > m`.
Therefore the winning removal `r` is blocked when `|r − s| ≤ m`.
The blocked values of `s` for this one winning removal `r` form the interval

    r − m ≤ s ≤ r + m.

You lose from `(n, s)` only when **every** winning removal is blocked.
In symbols, `s` must be in the interval for `r` for every `r in A_n`.
That is an intersection of intervals.

- If there are no winning removals (`A_n` is empty), then there is nothing to block.
  Every `s` from `1` to `k` loses, so the row is full.
- If there are winning removals, the intersection starts at `max A_n − m` and ends at `min A_n + m`.
  It cannot go below `1` or above `k`, so we clip it.
  The intersection of intervals is always one interval (or empty).
  For `m = 1`, it has at most three integers.

This proves the interval formula.

Now think about memory.
To find the winning removals for heap `n`, you only ask whether each `r` is in row `Q_(n − r)`.
There are only `k` possible values of `r`, so you only need the previous `k` rows.
That is finite memory.

Finally, each row is a subset of a `k`-element set, so there are only `2^k` possible rows.
A list of `k` rows therefore has only `2^(k²)` possible values.
If the game runs long enough, two such lists must be identical.
After that, the same deterministic rule produces the same next row, then the same next list, and so on forever.
That is the pigeonhole argument for periodicity.

## 6. Worked example

Take `k = 5`, `m = 1`, so the game is `D(5, 1)`.
The table gives `A_n` and `Q_n` for `n = 0, ..., 8`.
Every entry is checked by `simplified/verify_examples.py` as example EX-A1.

| `n` | `A_n` (winning removals) | `Q_n` (losing previous removals `s`) | Start `n` |
|---:|---|---|---|
| 0 | `∅` | `{1, 2, 3, 4, 5}` (full) | P |
| 1 | `{1}` | `{1, 2}` | N |
| 2 | `{1, 2}` | `{1, 2}` | N |
| 3 | `{1, 2, 3}` | `{2}` | N |
| 4 | `{2, 4}` | `{3}` | N |
| 5 | `{2, 5}` | `∅` | N |
| 6 | `∅` | `{1, 2, 3, 4, 5}` (full) | P |
| 7 | `{1, 3}` | `{2}` | N |
| 8 | `{2}` | `{1, 2, 3}` | N |

Read row `n = 4`.
`A_4 = {2, 4}` has two winning removals.

- Removal `2` is blocked when `|2 − s| ≤ 1`, which means `s in {1, 2, 3}`.
- Removal `4` is blocked when `|4 − s| ≤ 1`, which means `s in {3, 4, 5}`.

Both must hold, so `s` must be in `{1, 2, 3} ∩ {3, 4, 5} = {3}`.
Thus `Q_4 = {3}`.

Read row `n = 5`.
`A_5 = {2, 5}`.

- Removal `2` is blocked for `s in {1, 2, 3}`.
- Removal `5` is blocked for `s in {4, 5}` (the interval `[4, 6]` clipped to `1..5`).

The intersection is empty, so `Q_5 = ∅`.
Note that the start `n = 5` is still N, because `A_5` is not empty.
An empty row and a P starting position are different ideas.

Row `n = 3` shows the warning from the foundations chapter.
`A_3 = {1, 2, 3}` is not empty.
All three winning removals are blocked only for `s = 2`.
So `Q_3 = {2}`.

See [EX-A2 in WORKED_EXAMPLES.md](WORKED_EXAMPLES.md#ex-a2-interval-intersection-for-d51) for the interval picture.

![Interval intersection example](figures/theorem_a_interval_intersection.svg)

## 7. Rigorous proof

### Step 1: A move reaches a P-state exactly when its removal is in `A_n`

**Claim.** From state `(n, s)`, the legal move `r` reaches a P-position if and only if

    r is in A_n and |r − s| > m.

**Proof.**
The move `r` is legal exactly when `1 ≤ r ≤ min(k, n)` and `|r − s| > m`.
After the move the state is `(n − r, r)`.
By the definition of the row `Q_(n − r)`, this new state is P exactly when `r` is in `Q_(n − r)`.
By the definition of `A_n`, this holds exactly when `r` is in `A_n`.
Combine the two conditions. ∎

### Step 2: Proof of Theorem A1 (interval classification)

**Case 1: `A_n = ∅`.**
By Step 1, no legal move from `(n, s)` reaches a P-position, for any `s in {1, ..., k}`.
So every `(n, s)` is a P-position.
Hence `Q_n = {1, ..., k}`, the full row.

**Case 2: `A_n ≠ ∅`.**
The set `A_n` is a subset of `{1, ..., min(k, n)}`, so it is finite and nonempty.
Thus `max A_n` and `min A_n` exist.

For a fixed `s in {1, ..., k}`, the state `(n, s)` is P exactly when no legal move reaches a P-position.
By Step 1, this means:

    for every r in A_n, the condition |r − s| > m is false.

Equivalently,

    for every r in A_n, |r − s| ≤ m.

By the absolute-value inequality, this is

    for every r in A_n, r − m ≤ s ≤ r + m.

So `s` must be in the intersection of the intervals `[r − m, r + m]` over all `r in A_n`.
The largest left endpoint is `max A_n − m`.
The smallest right endpoint is `min A_n + m`.
Therefore the intersection is

    [max A_n − m, min A_n + m].

Now restrict to the allowed values `1 ≤ s ≤ k`.
Clipping gives

    Q_n = [ max(1, max A_n − m), min(k, min A_n + m) ] ∩ Z.

If the left endpoint is larger than the right endpoint, the interval has no integer and the row is empty.
This is an interval of consecutive integers, or the empty set.
That proves the shape claim.

For the size bound, suppose `Q_n` is not full.
Then either `Q_n` is empty (zero entries), or it is the clipped interval above.
Its number of entries is at most

    (min(k, min A_n + m) − max(1, max A_n − m) + 1)
    ≤ (min A_n + m) − (max A_n − m) + 1
    ≤ (max A_n + m) − (max A_n − m) + 1
    = 2m + 1,

because `min A_n ≤ max A_n`.
This proves Theorem A1. ∎

**Remark on the full-row case.**
The formula in Case 2 can also produce `{1, ..., k}`.
For example, `D(3, 1)`, `n = 4` has `A_4 = {2}` and
`Q_4 = [max(1, 1), min(3, 3)] = {1, 2, 3}`.
So Theorem A1 is stated as "if `A_n = ∅`, then `Q_n` is full".
It is not stated as "if and only if".

### Step 3: Proof of Lemma A2 (finite memory)

Fix `n ≥ k`.
For every `r` with `1 ≤ r ≤ min(k, n)`, we have `min(k, n) = k`.
The condition `r in Q_(n − r)` tests membership in the row with index `n − r`.
As `r` runs from `1` to `k`, the index `n − r` runs from `n − 1` down to `n − k`.
Thus

    A_n = { r in {1, ..., k} : r is in Q_(n − r) }

is completely determined by the `k` rows `Q_(n − 1), ..., Q_(n − k)`.
Once `A_n` is known, Theorem A1 determines `Q_n`.
So the map

    (Q_(n − k), ..., Q_(n − 1)) ↦ Q_n

is deterministic. ∎

### Step 4: Windows of rows

For `n ≥ 0`, define the window of length `k`:

    W_n = (Q_n, Q_(n + 1), ..., Q_(n + k − 1)).

We may build `W_(n + 1)` from `W_n`.
The only new row in `W_(n + 1)` is `Q_(n + k)`.
Its index satisfies `n + k ≥ k`.
By Lemma A2, `Q_(n + k)` is determined by the `k` rows

    Q_(n + k − 1), Q_(n + k − 2), ..., Q_n,

which are exactly the entries of `W_n`.
So `W_(n + 1)` is a deterministic function of `W_n`.

### Step 5: Proof of Theorem A3 (eventual periodicity)

Each row `Q_n` is a subset of `{1, ..., k}`.
There are `k` elements in that set, and each element is either in the row or not.
So there are at most `2^k` possible rows.

A window `W_n` is an ordered list of `k` rows.
Each of the `k` entries has at most `2^k` possible values.
So there are at most

    (2^k)^k = 2^(k·k) = 2^(k²)

possible windows.

Consider the `2^(k²) + 1` windows

    W_0, W_1, ..., W_(2^(k²)).

They take values in a set of at most `2^(k²)` possible windows.
By the pigeonhole principle, two of them are equal.
Say

    W_i = W_j    with 0 ≤ i < j.

Let `p = j − i ≥ 1`.
Because the successor map is deterministic (Step 4),

    W_(i + 1) = W_(j + 1).

Apply the same argument again:

    W_(i + 2) = W_(j + 2),

and so on.
By induction on `d ≥ 0`,

    W_(i + d) = W_(j + d) = W_(i + p + d)    for every d ≥ 0.

(The letter `d` is a shift counter here; it is not the distance parameter `m`.)
The first row of `W_(i + d)` is `Q_(i + d)`.
So

    Q_(n + p) = Q_n    for every n ≥ i.

This proves that the row sequence is eventually periodic, with preperiod start `i` and period `p`.

Now consider the unrestricted starting-position outcome.
Let `start(n)` be P when the start with `n` counters is a P-position.
By Section 4 of the foundations, `start(n)` is P exactly when `A_n = ∅`.

For `n ≥ k`, Lemma A2 expresses `A_n` using only `Q_(n − 1), ..., Q_(n − k)`.
For `n ≥ i + k`, all these indices are at least `i`.
So `Q_(n − r + p) = Q_(n − r)` for every `r = 1, ..., k`.
Therefore `A_(n + p) = A_n`.
Hence `start(n + p) = start(n)` for every `n ≥ i + k`.

The starting outcome sequence is therefore eventually periodic with period `p`.
This proves Theorem A3. ∎

### Step 6: Proof of Corollary A4

Put `m = 1` in the size bound of Theorem A1.
A non-full row has at most `2 · 1 + 1 = 3` entries.
It is empty or an interval of one, two, or three consecutive integers. ∎

### Step 7: Proof of Remark A5

Take `k = 1`, `m = 0`.
The only allowed removal is `r = 1`.
After `s = 1`, the next removal `r = 1` must satisfy `|1 − 1| > 0`, which is false.
So any state `(n, 1)` with `n ≥ 1` has no legal move and is P.
Thus `Q_n = {1}` for all `n ≥ 0`.

For starting positions:

- `n = 0` has no legal move, so start `0` is P.
- For `n ≥ 1`, the first player removes `1` counter.
  The opponent then faces `(n − 1, 1)` with no legal move, so the first player wins.
  Thus start `n` is N for every `n ≥ 1`.

The starting sequence is `P, N, N, N, ...`.
It has period `1` from `n = 1`, but `start(0) ≠ start(1)`, so period `1` does not hold from `n = 0`.
Thus the word "eventually" cannot be removed. ∎

![State change diagram](figures/theorem_a_state_flow.svg)

## 8. Why the result matters

1. **It gives an exact description of every row.**
   Before Theorem A, a row is a set of up to `k` values.
   After Theorem A, every row is empty, full, or one interval of length at most `2m + 1`.
   For `m = 1`, every non-full row has at most three entries.

2. **It replaces the per-state game rule by a short set formula.**
   Instead of testing every state `(n, s)` against every legal removal, we compute `A_n` once and apply the interval formula.
   Section 9 measures this saving.

3. **It proves eventual periodicity without guessing a period.**
   The proof does not need a formula for the period.
   It shows that a repeat must happen because there are finitely many `k`-row windows.

4. **It is the engine behind Theorems B and C.**
   Theorem B uses the exact recurrence to compute rows and to prove that a repeated window repeats forever.
   Theorem C uses the same interval formula in the universal game, where the upper bound `k` is removed.
   Both later theorems depend on the correctness of Theorem A1.

5. **It separates "eventually" from "from the start".**
   The `k = 1`, `m = 0` example shows that a certificate must check a finite prefix.
   Theorem B uses exactly this idea in its starting-position bridge.

## 9. Does the interval method save computation?

This section reports a real, reproducible measurement.
It does not claim a general complexity theorem beyond the two algorithms described here.

### 9.1 Two algorithms

**State-by-state method (traditional).**
For each heap `n = 1, ..., N`:

- for each previous removal `s = 1, ..., k`:
  - test candidate removals `r = 1, ..., min(k, n)` one by one;
  - if a legal removal reaches a P-state, `(n, s)` is N and the loop stops;
  - if no legal removal qualifies, `(n, s)` is P.

This follows the definition directly.
The worst-case work is proportional to `N · k · k = N k²` candidate tests.
Early stopping makes the average smaller, but the work still has a factor `k` for the loop over `s`.

**Interval method (Theorem A).**
For each heap `n = 1, ..., N`:

- scan `r = 1, ..., min(k, n)` once and record which `r` belong to `Q_(n − r)`;
- keep the smallest and largest winning removal;
- build the whole row `Q_n` from the interval formula.

This does one membership test per candidate removal, not one per state.
The work is proportional to `N · k = N k` membership tests, plus the cost of building each row.
For `m = 1`, a row has at most three entries unless it is full, so building a row is cheap.

So the interval formula removes one loop: the loop over `s`.
The expected saving grows with `k`.

### 9.2 Benchmark protocol

The script `simplified/benchmark_interval.py` compares three exact solvers:

1. `state_by_state`: the state-by-state method above;
2. `interval_solver`: the Theorem A recurrence;
3. `fast_interval_solver`: the event-driven interval solver already in the original repository (`src/fast_solver.py`).

The first two use the same bit-mask row representation, so the comparison is not a trick of data structures.
All three must produce exactly the same rows and starting outcomes on every benchmark case; the script stops with an error if any result differs.

Settings for the main table:

- game parameter `m = 1`;
- `k in {8, 16, 32, 64, 128}`;
- heap sizes `n = 0, ..., N` with `N = 2000`;
- Python 3.12.7 on Windows, standard library only;
- wall-clock time is the median of 3 runs;
- operation counts are exact and do not depend on the machine.

The full CSV is at [`benchmarks/interval_benchmark.csv`](benchmarks/interval_benchmark.csv).
It also contains control runs for `m = 0` and `m = 2` with `k in {8, 16, 32, 64}`.

### 9.3 Measured result for `m = 1`

| `k` | State-by-state candidate checks | Interval candidate checks | Check ratio | State time (ms) | Interval time (ms) | Time speedup | Event-solver time (ms) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 78,211 | 15,972 | 4.90× | 13.997 | 3.306 | 4.23× | 1.848 |
| 16 | 286,405 | 31,880 | 8.98× | 48.188 | 4.962 | 9.71× | 1.802 |
| 32 | 956,151 | 63,504 | 15.06× | 159.573 | 10.367 | 15.39× | 1.985 |
| 64 | 3,864,477 | 125,984 | 30.67× | 635.680 | 16.833 | 37.76× | 1.991 |
| 128 | 13,852,855 | 247,872 | 55.89× | 2279.776 | 28.839 | 79.05× | 1.781 |

The three solvers agree on every case.
The control runs for `m = 0` and `m = 2` show the same direction.
At `k = 64`, the state-by-state/interval check ratios are `29.55×` for `m = 0` and `29.05×` for `m = 2`, with time speedups of `40.51×` and `38.19×`.

![Benchmark plot](figures/benchmark_interval.svg)

### 9.4 What the measurement shows and does not show

What it shows:

- For these exact Python implementations, the interval recurrence uses far fewer candidate tests than the state-by-state method.
- The ratio grows with `k`: from about `5×` at `k = 8` to about `56×` at `k = 128` for `m = 1`.
  This matches the `N k` versus `N k²` explanation.
- The wall-clock time also improves on this machine, by about `4.2×` to `79×` in the measured range.
- The event-driven solver in the original repository is faster still, because it uses the interval shape in a stronger way: each non-full row registers only its few attacks, rather than scanning all `k` candidate removals.
  It is a separate implementation optimization; Theorem A is the structural result that makes the interval shape available.

What it does not show:

- It is not a proof that one algorithm is faster in every language or on every machine.
  Wall-clock numbers depend on hardware and on Python.
- It is not a lower bound against all possible algorithms.
- It does not cover large `m`.
  For large `m`, non-full rows can be long, and the cost of building a row grows.
- The benchmark uses `N = 2000`; the operation counts are exact for that `N`, and the growth trend is the structural part of the result.

**Answer to the research question.**
Yes, for this game and these exact implementations, the interval classification gives a meaningful computational improvement over the state-by-state method.
The evidence is the deterministic reduction in candidate checks and the measured wall-clock speedup.
The improvement is a consequence of the exact row shape, not an extra assumption.

## 10. Limitations

- Theorem A does not give the least period.
  It proves that some period exists and that the least period is at most the number of `k`-row windows, but that bound `2^(k²)` is huge and not tight.
- Theorem A does not give a formula for the period in terms of `k` and `m`.
- Theorem A does not give a closed form for which `n` are P starting positions.
  It only shows that the starting sequence is eventually periodic.
- The theorem is stated for fixed `k` and `m`.
  It does not give a uniform formula that works for all `k` at once.
- The benchmark measures two specific Python algorithms and one existing event solver.
  It is evidence about those implementations, not a theorem about all programs.
- The proof is symbolic and does not depend on the computer.
  The benchmark and the worked examples are computational checks, not part of the proof.

## 11. Practice questions

Full questions and answers are in [PRACTICE_QUESTIONS.md](PRACTICE_QUESTIONS.md), Part B.
Short version:

1. In `D(5, 1)` at `n = 4`, compute `Q_4` from `A_4 = {2, 4}`.
   (Answer: `{3}`.)
2. In `D(6, 2)` at `n = 4`, the direct solver gives `A_4 = {1, 2, 3, 4}`.
   Use the interval formula to find `Q_4`.
   (Answer: `[max(1, 4 − 2), min(6, 1 + 2)] = [2, 3] = {2, 3}`.)
3. Explain why `A_n = ∅` makes `Q_n` full, and why the converse is false.
   (Use `D(3, 1)`, `n = 4`.)
4. How many windows of `k = 2` rows exist at most?
   (Answer: `2^(2²) = 16`.)
5. Give an example of a game where the starting sequence is eventually periodic but not periodic from `n = 0`.
   (Answer: `D(1, 0)`, starts `P, N, N, N, ...`.)

## 12. Verification

Run from the repository root:

```sh
python simplified/verify_examples.py
```

It checks the interval formula against its own direct solver on 2,820 `(k, m, n)` cases, and checks the row shape and size bound on the non-full rows in those cases.
It also checks key facts from the worked examples, including `D(5, 1)`, `D(7, 1)`, `D(4, 1)`, `D(2, 0)`, and `D(1, 0)`.
It prints `PASS` and the number of checks.

The original repository verifiers make the same kind of comparison for small parameters (for example, `k = 1, ..., 12` and `m = 0, ..., 4`; their heap horizons differ) in `methodology/theorem_B/verify_theorems_ab.py` and `src/verify_theorem_A.py`.
See [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) for the actual results on this branch.
