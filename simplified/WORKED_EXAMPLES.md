# Worked Examples

Key asserted values from every example section in this file are checked by [`verify_examples.py`](verify_examples.py), which uses its own direct legal-move solvers.
Run it from the repository root:

```sh
python simplified/verify_examples.py
```

Each example has an ID such as **EX-A1**.
The script asserts the expected values for those key facts, checks that every `EX-` heading is present, and checks the displayed 43-bit sequence in [THEOREM_C.md](THEOREM_C.md).
It does not parse every number in the prose or in the tables; if you change an unasserted number, the script will not notice.

---

## Part A: Theorem A examples

### EX-A1: Direct rows for `D(5, 1)`

Let `k = 5` and `m = 1`.
The starting row is full: `Q_0 = {1, 2, 3, 4, 5}`, and `A_0 = ∅`.
For each `n`, compute `A_n = { r in 1..min(5,n) : r in Q_(n−r) }`.
Then compute `Q_n` from the interval formula.

| `n` | `A_n` | `Q_n` | Start `n` |
|---:|---|---|---|
| 0 | `∅` | `{1,2,3,4,5}` | P |
| 1 | `{1}` | `{1,2}` | N |
| 2 | `{1,2}` | `{1,2}` | N |
| 3 | `{1,2,3}` | `{2}` | N |
| 4 | `{2,4}` | `{3}` | N |
| 5 | `{2,5}` | `∅` | N |
| 6 | `∅` | `{1,2,3,4,5}` | P |
| 7 | `{1,3}` | `{2}` | N |
| 8 | `{2}` | `{1,2,3}` | N |

Sample checks:

- `n = 1`: `r = 1` is in `Q_0`; `A_1 = {1}`. The interval is `[1, 2]`.
- `n = 3`: `r = 1, 2, 3` are in `Q_2, Q_1, Q_0`; `A_3 = {1, 2, 3}`.
  The intersection of `[0, 2]`, `[1, 3]`, and `[2, 4]` is `{2}`.
- `n = 5`: `A_5 = {2, 5}`. The intervals `[1, 3]` and `[4, 6]` do not overlap, so `Q_5 = ∅`.
- `n = 6`: no `r` from `1` to `5` lies in the matching row, so `A_6 = ∅` and `Q_6` is full.
  Because `A_6 = ∅`, the start `6` is P, even though `6 > k = 5`.

**Lesson:** `Q_n` is full when `A_n = ∅`; a full row appears here at `n = 0` and at `n = 6`.
The start outcome is decided by whether `A_n` is empty, not by whether `Q_n` is empty.

### EX-A2: Interval intersection for `D(5,1)`

This is the example in the interval figure.

For `n = 4`, `A_4 = {2, 4}`.

- From `r = 2`: `s` must satisfy `|s − 2| ≤ 1`, so `s in {1, 2, 3}`.
- From `r = 4`: `s` must satisfy `|s − 4| ≤ 1`, so `s in {3, 4, 5}`.

The intersection is `{3}`.
So `Q_4 = {3}`.

For `n = 5`, `A_5 = {2, 5}`.

- From `r = 2`: `s in {1, 2, 3}`.
- From `r = 5`: `s in {4, 5}` after clipping `[4, 6]` to `1..5`.

The intersection is empty.
So `Q_5 = ∅`.

![Interval intersection](figures/theorem_a_interval_intersection.svg)

**Lesson:** the row is the intersection of the blocking intervals `[r − m, r + m]`, clipped to `1 ≤ s ≤ k`.
When the winning removals are more than `2m` apart, the row is empty.

### EX-A3: Length-three interval, empty row, and full row in `D(7,1)`

Take `k = 7`, `m = 1`.

| `n` | `A_n` | `Q_n` | Start `n` |
|---:|---|---|---|
| 6 | `{6}` | `[5, 7] = {5,6,7}` | N |
| 7 | `{3, 7}` | `∅` | N |
| 8 | `∅` | `{1,2,3,4,5,6,7}` | P |
| 9 | `{1}` | `[1, 2]` | N |
| 10 | `{1, 2}` | `[1, 2]` | N |

At `n = 6`, `A_6 = {6}`.
The row is `[6 − 1, 6 + 1] = [5, 7]`, which has `3 = 2m + 1` entries.
This is the largest possible non-full row for `m = 1`.

At `n = 7`, `A_7 = {3, 7}`.
The gap `7 − 3 = 4 > 2`, so the blocking intervals `[2, 4]` and `[6, 8]` do not overlap.
Thus `Q_7 = ∅`.

At `n = 8`, no removal `1, ..., 7` matches the corresponding row, so `A_8 = ∅`.
The row is full and the start `8` is P.

**Lesson:** a non-full row has at most `2m + 1` entries; for `m = 1` this is at most three.
The full row can occur when `A_n = ∅`.

### EX-A4: Periodicity with a nonzero preperiod

**Game `D(5, 1)`.**
The rows for `n = 0, ..., 14` are:

| `n` | `Q_n` |
|---:|---|
| 0 | full `{1,2,3,4,5}` |
| 1 | `[1,2]` |
| 2 | `[1,2]` |
| 3 | `{2}` |
| 4 | `{3}` |
| 5 | `∅` |
| 6 | full |

The block from `n = 3` to `n = 8` is

    {2}, {3}, ∅, full, {2}, [1, 3].

The block from `n = 9` to `n = 14` is

    {2}, {3}, ∅, full, {2}, [1, 3].

They are equal: `Q_(3+i) = Q_(9+i)` for `i = 0, ..., 5`.
So the row sequence has period `6` from `t = 3`.
The rows before `n = 3` do not follow this period.
The starting outcomes are P exactly at multiples of `6`: `0, 6, 12, 18, ...`.
For this game, the starting sequence is already periodic from `n = 0`.
Theorem A guarantees period `6` for starts from `t + k = 3 + 5 = 8`, which is true because `6` is a multiple of the least start period `6`.

**Game `D(4, 1)`.**
The rows for `n = 0, ..., 12` are:

| `n` | `Q_n` |
|---:|---|
| 0 | full `{1,2,3,4}` |
| 1 | `[1,2]` |
| 2 | `[1,2]` |
| 3 | `{2}` |
| 4 | `{3}` |
| 5 | `[1,3]` |
| 6 | `[1,2]` |
| 7 | `{2}` |
| 8 | `[2,3]` |
| 9 | `[1,3]` |
| 10 | `[1,2]` |
| 11 | `{2}` |
| 12 | `[2,3]` |

The block `Q_5, Q_6, Q_7, Q_8` equals the block `Q_9, Q_10, Q_11, Q_12`.
So the rows repeat with period `4` from `t = 5`.
The starts are `P, N, N, N, ...`: only start `0` is P in the checked range.
The sequence of starts is eventually constant (period `1`), which is also periodic with period `4`.

**Game `D(1, 0)` (the remark in Theorem A).**
Every row is `{1}`, so the row sequence is constant (period `1` from `n = 0`).
The starts are `P, N, N, N, ...`.
Start `0` is P, and every `n ≥ 1` is N because the first player removes `1` and leaves a state with no legal move.
The start sequence has period `1` only from `n = 1`, not from `n = 0`.

**Lesson:** the theorem must say *eventually*.
Different sequences from the same game can have different preperiods and different least periods.

### EX-A5: Pure periodicity in `D(2, 0)`

Take `k = 2`, `m = 0`.
The rows and starts repeat with period `3` from `n = 0`:

| `n` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---|---|---|---|---|---|---|---|---|
| `Q_n` | full | `{1}` | `∅` | full | `{1}` | `∅` | full | `{1}` | `∅` |
| start | P | N | N | P | N | N | P | N | N |

Here `A_3 = ∅`, so start `3` is P; the pattern is exactly periodic with period `3`.

**Lesson:** a periodic pattern can start at `n = 0`; the theorem does not require a preperiod, it only allows one.

---

## Part B: Theorem B examples

### EX-B1: Losing starts for `D(58, 1)`

Use the direct solver.
The losing starts through `800` are:

    0, 86, 145, 204, 290, 349, 408, 494, 553, 612, 698, 757.

The gaps are:

    86, 59, 59, 86, 59, 59, 86, 59, 59, 86, 59.

Reduce modulo `204`:

| `n` | `n mod 204` | Losing? | Predicted by `n mod 204 in {0, 86, 145}` |
|---:|---:|---|---|
| 0 | 0 | P | P |
| 86 | 86 | P | P |
| 145 | 145 | P | P |
| 204 | 0 | P | P |
| 290 | 86 | P | P |
| 349 | 145 | P | P |
| 408 | 0 | P | P |
| 494 | 86 | P | P |
| 553 | 145 | P | P |
| 612 | 0 | P | P |
| 698 | 86 | P | P |
| 757 | 145 | P | P |

The formula is

    start(n) is P  ⇔  n mod 204 ∈ {0, 86, 145}.

The first period `0..203` has exactly three losing starts: `0`, `86`, `145`.

**Lesson:** the periodic pattern has period `204 = 2 · 58 + 88` and residue set `{0, 86, 58 + 87}`.

### EX-B2: The repeated window and the bridge

For `k = 58`, compute rows with the Theorem A recurrence.
The certificate is:

    t = 58,
    p = 204,
    k = 58,
    window equality: Q_(58+i) = Q_(262+i) for i = 0, 1, ..., 57,
    bridge end = 58 + 58 + 204 − 1 = 319.

Some sample rows show how the equality works:

| Row | Value | Matching row one period later | Value |
|---:|---|---:|---|
| `Q_58` | `[57, 58]` | `Q_262` | `[57, 58]` |
| `Q_86` | full `{1, ..., 58}` | `Q_290` | full `{1, ..., 58}` |
| `Q_115` | `∅` | `Q_319` | `∅` |
| `Q_145` | full `{1, ..., 58}` | `Q_349` | full `{1, ..., 58}` |

Inside the first window `n = 58, ..., 115` there are:

- `28` interval rows (`n = 58, ..., 85`),
- `1` full row (`n = 86`),
- `29` empty rows (`n = 87, ..., 115`).

The exact direct solver checks the starting formula for `n = 0, 1, ..., 319`.
It matches at every `n`.

Why this proves all `n`:

1. The repeated window gives `Q_(n + 204) = Q_n` for every `n ≥ 58` (Lemma B1).
2. Starting outcomes depend only on the previous `k = 58` rows, so `start(n + 204) = start(n)` for every `n ≥ 58 + 58 = 116` (Lemma B2).
3. The check covers `0, ..., 319`. Every `n > 319` can be reduced by multiples of `204` to a checked `n'` in `[116, 319]`, and the formula has period `204`.

**Lesson:** the finite check through `319` is not a sample. It covers the exact bridge needed by the induction.

### EX-B3: Least period for `k = 58`

The losing residues are `R = {0, 86, 145}` modulo `204`.
Suppose a shift by `d` with `1 ≤ d ≤ 203` fixed `R`.

A nonzero shift has no fixed residue.
The cycle length of the shift divides the size of `R`, which is `3`.
The cycle length is not `1`, so it is `3`.
Therefore `R` would be one cycle:

    R = {x, x + 204/3, x + 2 · 204/3} = {x, x + 68, x + 136}.

Since `0 in R`, this forces `R = {0, 68, 136}`.
But the real set is `{0, 86, 145}`.
Contradiction.

So no smaller positive period exists.
`204` is the least starting period.
There is also no smaller eventual full-state period: any eventual full-state period `d` would be an eventual starting period, and the purely `204`-periodic starting sequence has least period `204`, so `204` divides `d` and `d ≥ 204`.

**Lesson:** the minimality proof uses the structure of the residue set, not an exhaustive search.
The verifier also checks all `203` nonzero shifts for `k = 58` as an extra finite confirmation.

### EX-B4: Full-state period vs starting period (`k = 53`, `A = 54`)

Consider the supplementary fixed case with template `T(53, 54)`.
The candidate period is

    p = 2 · 53 + 54 + 2 = 162,
    R = {0, 54, 108} mod 162.

The losing starting heaps are

    0, 54, 108, 162, 216, 270, 324, ...

These are exactly the multiples of `54`.
So the least starting period is `54`.

The full-state row window repeats at displacement `162` from `t = 0`:

    Q_0, ..., Q_52 = Q_162, ..., Q_214.

The bridge end is `0 + 53 + 162 − 1 = 214`.

Thus the certificate uses a full-state period of `162`, which is `3 × 54`, while the least starting period is `54`.
A search limited to displacement `54` does not find this `t = 0` certificate; the certificate needs displacement `162`. The verifier also finds no displacement-`54` full-state window through the checked range (`n ≤ 400`).

**Lesson:** full-state periodicity and starting-position periodicity are different.
A full-state period can be a multiple of the least starting period.
This example is outside the `A = 86` regime; it is in the supplementary `A = 54` certificates.

### EX-B5: Boundary failures at `k = 57` and `k = 79`

Take `A = 86`.

**Lower boundary `k = 57`.**
Here

    p = 2 · 57 + 86 + 2 = 202,
    R = {0, 86, 144}.

At `n = 58`: `58 mod 202 = 58`, which is not in `R`, so the template predicts N.
The exact solver says start `58` is P.
This is the first mismatch.

**Upper boundary `k = 79`.**
Here

    p = 2 · 79 + 86 + 2 = 246,
    R = {0, 86, 166}.

At `n = 492`: `492 mod 246 = 0`, which is in `R`, so the template predicts P.
The exact solver says start `492` is N.
This is the first mismatch.

**Lesson:** a template can agree with the exact outcomes for many `n` and still fail later.
This is why Theorem B uses a proof (window + bridge), not a long table.

---

## Part C: Theorem C examples

### EX-C1: The base rows of the universal game

The universal game is `D(∞, 1)`.
The base rows are computed directly from `A_n = {r in 1..n : r in Q_(n−r)}` and the interval lemma.

| `n` | `A_n` | `Q_n` | `r(n)` | Universal start |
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

So the base values are

    r(0), ..., r(9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1.

Check the finite restriction lemma with `k = 30`:
for every `n = 0, ..., 30`, the row `Q_n^(30)` of `D(30, 1)` equals `Q_n ∩ {1, ..., 30}`, and the starting outcomes agree.
This is checked by `verify_examples.py`.

**Lesson:** `Q_0` is not empty. The empty heap has no moves, so every previous removal makes `(0, s)` P.
`Q_0` is the only row that is not a finite interval: it is all positive integers.

### EX-C2: Building `r(n)` from the recurrence

Use `r(0..9) = 1,1,1,1,1,0,1,0,1,1`.

- `r(10) = 1 − r(5) = 1 − 0 = 1`.
- `r(11) = 1 − max(r(5), r(6)) = 1 − max(0, 1) = 0`.
- `r(12) = 1 − r(6) = 1 − 1 = 0`.
- `r(13) = 1 − max(r(6), r(7)) = 1 − max(1, 0) = 0`.
- `r(14) = 1 − r(7) = 1 − 0 = 1`.
- `r(15) = 1 − max(r(7), r(8)) = 1 − max(0, 1) = 0`.
- `r(22) = 1 − r(11) = 1 − 0 = 1`.
- `r(23) = 1 − max(r(11), r(12)) = 1 − max(0, 0) = 1`.
- `r(27) = 1 − max(r(13), r(14)) = 1 − max(0, 1) = 0`.
- `r(42) = 1 − r(21) = 1 − 0 = 1`.

The table for `t = 5, ..., 15`:

| `t` | `r(t)` | `r(t+1)` | `r(2t)` | `r(2t+1)` |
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

The indicator values for `n = 0, ..., 42` are

    1,1,1,1,1,0,1,0,1,1,1,0,0,0,1,0,0,0,0,0,0,0,
    1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1.

**Lesson:** the recurrence is a fast left-to-right way to build the sequence from the base values.
Each new pair of bits depends on two adjacent earlier bits.

### EX-C3: Truth tables for both recurrences

**Even step.** `r(2t) = 1 − r(t)`:

| `r(t)` | `r(2t)` |
|---:|---:|
| 0 | 1 |
| 1 | 0 |

**Odd step.** `r(2t + 1) = 1 − max(r(t), r(t + 1))`:

| `r(t)` | `r(t+1)` | `max` | `r(2t+1)` |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 |

So an odd index gives `1` only when **both** neighboring bits are `0`.

**Lesson:** the even step flips one bit; the odd step is a "both zero" detector.

### EX-C4: The boundary `t = 4`

The base values include `r(4) = 1`, `r(5) = 0`, `r(6) = 1`.

At `t = 4`:

- The even formula would give `r(8) = 1 − r(4) = 0`.
  But the direct solver gives `r(8) = 1`, because `Q_8 = {7, 8, 9}` is not empty.
- The odd formula would give `r(9) = 1 − max(r(4), r(5)) = 1 − max(1, 0) = 0`.
  But the direct solver gives `r(9) = 1`, because `Q_9 = {8, 9, 10}` is not empty.

At `t = 5`:

- `r(10) = 1 − r(5) = 1 − 0 = 1`. Correct; `Q_10 = {9, 10, 11}`.
- `r(11) = 1 − max(r(5), r(6)) = 1 − max(0, 1) = 0`. Correct; `Q_11 = ∅`.

**Lesson:** the restriction `t ≥ 5` is sharp.
It is not a typo or a cosmetic condition.

### EX-C5: Runs of `r(n)` and the run formulas

The maximal `1`-runs through `n = 170` are

    [0, 4], [6, 6], [8, 10], [14, 14], [22, 26],
    [30, 42], [54, 58], [86, 106], [118, 170].

The maximal `0`-runs through `n = 117` are

    [5, 5], [7, 7], [11, 13], [15, 21], [27, 29],
    [43, 53], [59, 85], [107, 117].

For the supplementary run formulas with odd `j ≥ 3`:

    G_(j,0) = (2 + 5 · 2^j) / 3,    L_(j,0) = (2^(j−1) − 1) / 3,
    G_(j,1) = (2 + 8 · 2^j) / 3,    L_(j,1) = (2^(j+1) − 1) / 3,
    G_(j,2) = (2 + 11 · 2^j) / 3,   L_(j,2) = (5 · 2^j − 1) / 3.

At `j = 3`:

- `G_(3,0) = (2 + 40)/3 = 14`, `L_(3,0) = (4 − 1)/3 = 1`: run `[14, 14]`.
- `G_(3,1) = (2 + 64)/3 = 22`, `L_(3,1) = (16 − 1)/3 = 5`: run `[22, 26]`.
- `G_(3,2) = (2 + 88)/3 = 30`, `L_(3,2) = (40 − 1)/3 = 13`: run `[30, 42]`.

At `j = 5`:

- `G_(5,0) = (2 + 160)/3 = 54`, `L_(5,0) = (16 − 1)/3 = 5`: run `[54, 58]`.
- `G_(5,1) = (2 + 256)/3 = 86`, `L_(5,1) = (64 − 1)/3 = 21`: run `[86, 106]`.
- `G_(5,2) = (2 + 352)/3 = 118`, `L_(5,2) = (160 − 1)/3 = 53`: run `[118, 170]`.

These formulas are proved in the original manuscript and moved to [supplementary/RUN_HIERARCHY.md](supplementary/RUN_HIERARCHY.md).
The simplified verifier checks the runs through `170` directly against the recurrence and direct solver.

**Lesson:** long runs of zeros in `r` produce the long runs of ones at doubled positions.
The supplementary run hierarchy describes this self-similar structure.

### EX-C6: `r(n)` is not a starting outcome

The table compares the universal row indicator `r(n)` with starting outcomes.

| `n` | `r(n)` | Universal start | Start in `D(58,1)` | Start in `D(5,1)` |
|---:|---:|---|---|---|
| 0 | 1 | P | P | P |
| 1 | 1 | N | N | N |
| 5 | 0 | N | N | N |
| 6 | 1 | N | N | P |
| 54 | 1 | N | N | — |
| 86 | 1 | N | P | — |
| 145 | 1 | N | P | — |

Three facts to notice:

1. `r(1) = 1`, but the start `1` is N in both the universal game and `D(58, 1)`.
2. `r(6) = 1`, but the start `6` is N in the universal game and in `D(58, 1)`, while it is P in `D(5, 1)`.
   The starting outcome depends on `k`.
3. Start `86` is P in `D(58, 1)`, while it is N in the universal game.
   The value `r(86) = 1` by itself does not decide either outcome.

![Indicator versus starts](figures/indicator_vs_starts.svg)

**Lesson:** `r(n)` answers "is row `Q_n` nonempty?".
It does not answer "is heap `n` a losing start?".
The historical `VERIFICATION_FINDINGS.md` note confused these two questions; the simplified package keeps them separate.
