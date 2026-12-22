# Theorem B: A Certified Periodic Regime (`A = 86`)

**Status:** Computer-assisted proof for 21 fixed values `k = 58, ..., 78`.
Each fixed value uses exact finite certificates plus two valid induction lemmas.
There is no parameter-uniform symbolic proof for arbitrary `k`.
**Share of the simplified research explanation:** about 20%.
**Prerequisites:** [THEOREM_A.md](THEOREM_A.md), especially Lemma A2 and Theorem A3; [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md), Sections 6 and 9.
**Primary source:** `paper/theorems/theorem_B.tex`; certificates in `data/certificates/theorem_B_audit.csv`.

---

## 1. Research question

Fix `k = 58` and `m = 1`, so the game is `D(58, 1)`.
The unrestricted starting heap `n` is either losing (P) or winning (N).

1. Which heap sizes `n` are losing?
2. Can we prove the pattern for **all** `n ≥ 0`, not just for a long finite list?
3. How can we prove that the period we find is the least positive period?
4. What is the difference between full-state periodicity and starting-position periodicity?

The same method also proves an exact formula for every `k` from `58` to `78`.
The case `k = 58` is the representative case in this guide because its numbers are small and easy to check by hand or by a short script.

## 2. Required background

You need:

- the row `Q_n` and the row recurrence of Theorem A;
- the P-reaching set `A_n`;
- the fact that start `n` is P exactly when `A_n = ∅`;
- the idea of an eventually periodic sequence and its period;
- residues modulo `p`;
- the shift-orbit fact from [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md), Section 9;
- proof by induction.

Computer-assisted proof is used here.
A **finite certificate** is an exact computation that checks finitely many rows.
When a finite certificate is combined with a valid induction lemma, it proves an all-`n` statement.
The computer does not replace the induction; it supplies the finite base case.

## 3. Definitions of every variable

| Symbol | Meaning |
|---|---|
| `k` | Maximum removal; here `k = 58` for the main example, or `58 ≤ k ≤ 78` for the full theorem. |
| `m` | Distance parameter; here always `m = 1`. |
| `n` | Starting heap size; integer `n ≥ 0`. |
| `Q_n` | Row of one period: `Q_n = {s : (n,s) is P}`, using the values `s = 1, ..., k`. |
| `A_n` | P-reaching removals: `A_n = {r : 1 ≤ r ≤ min(k,n), r in Q_(n−r)}`. |
| `p` | Period. For the `A = 86` regime, `p = 2k + 88`. |
| `R` | Set of losing residues: `R = {0, 86, k + 87}` modulo `p`. |
| `t` | Start index of the repeated `k`-row window. |
| `bridge` | Last starting heap that must be checked: `t + k + p − 1`. |
| `T(k, A)` | Template `n mod (2k + A + 2) ∈ {0, A, k + A + 1}`. |

## 4. Main theorem and the representative case

### Theorem B

For every integer `k` with `58 ≤ k ≤ 78`, the unrestricted starting position of `D(k, 1)` with `n` counters is losing precisely when

    n mod (2k + 88) ∈ {0, 86, k + 87}.

The least positive period of the starting-position sequence is `2k + 88`.

This is a family of 21 separate fixed-parameter theorems.
A single script can verify all 21 finite certificates.
The formula is not proved for `k` outside this list.

### Representative case: `k = 58`

Put `k = 58`.
Then

    p = 2k + 88 = 2(58) + 88 = 204,
    R = {0, 86, k + 87} = {0, 86, 145}.

**Claim for `k = 58`.**
The start `n` of `D(58, 1)` is losing precisely when

    n mod 204 ∈ {0, 86, 145},

and `204` is the least positive period.

The first losing heap sizes are

    0, 86, 145, 204, 290, 349, 408, 494, 553, 612, 698, 757, ...

The gaps repeat as

    86, 59, 59, 86, 59, 59, 86, 59, 59, ...

Notice:

- `86 = A`, the first parameter;
- `59 = k + 1`;
- `59 = k + 1`;
- `86 + 59 + 59 = 204 = 2k + 88 = 2k + A + 2`.

So the three residues in one period are `0`, `86`, and `86 + 59 = 145`.

## 5. Beginner-friendly explanation

Imagine writing the outcome of every start `n = 0, 1, 2, ...` in one long line.

For `k = 58`, the line begins with:

- `n = 0`: P (no move, so the first player loses);
- `n = 1, ..., 85`: N (all winning);
- `n = 86`: P;
- `n = 87, ..., 144`: N;
- `n = 145`: P;
- `n = 146, ..., 203`: N;
- `n = 204`: P;
- and then the same block of 204 outcomes repeats.

The block has three losing values: `0`, `86`, and `145`.
How do we know that the block repeats forever?
We do not guess from a long list.
We use two ideas.

**Idea 1: a repeated window of states repeats forever.**
A full state after some history records the heap size and the last removal.
It turns out that `58` consecutive rows of the table are enough to compute all later rows (Theorem A, Lemma A2).
If `58` consecutive rows at heap `58` equal the `58` rows at heap `58 + 204 = 262`, then every later row must also match.
The reason is that the rule for the next row is deterministic: same `58` rows in, same next row out.
Then the next window is the same, and so on forever.
So the **full state** repeats with period `204` from heap `58`.

**Idea 2: check the starting outcomes through one bridge.**
Starting outcomes depend only on the rows `Q_(n−1), ..., Q_(n−k)` and on whether `A_n` is empty.
Once the rows repeat with period `204` from heap `58`, the starting outcomes repeat with period `204` from heap `58 + 58 = 116`.
So we only need to check the starting outcomes from `n = 0` through one complete period after `116`, namely through

    116 + 204 − 1 = 319.

That finite check is the **bridge**.
We check with an exact solver that every `n` from `0` to `319` matches the rule `n mod 204 ∈ {0, 86, 145}`.
After `319`, the pattern is forced by the repeated rows.
This is why the finite check proves the formula for all `n`.

**Why is 204 the least period?**
The losing residues are `0`, `86`, and `145`.
If a smaller shift `d` repeated the pattern, that shift would have to cycle these three residues among themselves.
A nonzero shift modulo `204` cannot fix any residue, so it would have to move all three in one cycle of length three.
Then the three residues would have to be `x`, `x + 68`, `x + 136`, because `204 / 3 = 68`.
But our residues are `0`, `86`, `145`.
The gap `68` does not appear.
So no smaller shift works. Hence `204` is the least period.

## 6. How the periodic pattern is discovered

This is the order of work that leads to the theorem.
It is a method you can repeat.

1. **Compute exact starting outcomes.**
   Use the direct solver from [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) or `simplified/verify_examples.py`.
   For `D(58, 1)`, the losing starts through `800` are:

       [0, 86, 145, 204, 290, 349, 408, 494, 553, 612, 698, 757]

2. **Look at the gaps.**
   The gaps are:

       [86, 59, 59, 86, 59, 59, 86, 59, 59, 86, 59]

   The block `86, 59, 59` repeats.
   Its sum is `204`.
   So a candidate period is `204`.

3. **Check the residues.**
   Reduce every losing start modulo `204`:

       n:       0   86  145  204  290  349  408  494  553  612
       n mod 204: 0   86  145  0    86   145  0    86   145  0

   The residue set is `{0, 86, 145}`.

4. **Write the candidate formula.**
   `n` is losing if and only if `n mod 204` is `0`, `86`, or `145`.
   This is `T(58, 86)` with `p = 2k + A + 2 = 116 + 86 + 2 = 204`
   and `R = {0, A, k + A + 1} = {0, 86, 145}`.

5. **Find a repeated window of rows.**
   Compute the rows `Q_n` by Theorem A's exact recurrence.
   Search for the earliest `t` such that the `58` rows starting at `t` equal the `58` rows starting at `t + 204`.
   The first such `t` is `58`:

       Q_58, ..., Q_115  =  Q_262, ..., Q_319.

   In fact, in this window there are `28` interval rows, `1` full row (`Q_86`), and `29` empty rows.
   For example:

       Q_58 = Q_262 = [57, 58]
       Q_86 = Q_290 = full row {1, ..., 58}
       Q_115 = Q_319 = ∅
       Q_145 = full row {1, ..., 58}

6. **Check the bridge.**
   The bridge end is

       t + k + p − 1 = 58 + 58 + 204 − 1 = 319.

   Check the starting formula against the exact solver for every `n = 0, ..., 319`.
   It matches at every point.

7. **Apply the two lemmas.**
   The repeated window proves full-state periodicity with period `204` from heap `58`.
   The bridge proves the starting formula for all `n ≥ 0`.
   This is a computer-assisted proof for `k = 58`.

8. **Repeat for the other 20 values of `k`.**
   The script `methodology/theorem_B/verify_theorems_ab.py` finds the same kind of certificate for each `k = 58, ..., 78`.
   The values are summarized in Section 8.

![Theorem B certificate illustration](figures/theorem_b_k58_strip.svg)

## 7. Full-state periodicity vs starting-position periodicity

These two ideas are related, but they are not the same.

**Full-state periodicity.**
There are integers `t ≥ k` and `p ≥ 1` such that

    Q_(n + p) = Q_n    for every n ≥ t.

This says that every row of the game table repeats.
It is a statement about the history state `(n, s)` for every previous removal `s`.

**Starting-position periodicity.**
There are integers `t' ≥ 0` and `p ≥ 1` such that

    start(n + p) = start(n)    for every n ≥ t'.

This says only that the unrestricted outcome repeats.

### The link

For `n ≥ k`, the starting outcome is a function of the `k` rows `Q_(n−1), ..., Q_(n−k)`:

    start(n) is P  ⇔  A_n = ∅  ⇔  no r in {1, ..., k} has r in Q_(n−r).

Therefore:

- a full-state period `p` from `t` gives a starting-position period `p` from `t + k`;
- the least starting period can be **smaller** than a full-state period.

### The `k = 58` case

For `k = 58`, the certificate gives full-state period `204` from `t = 58`.
The starting-position formula is purely periodic with least period `204` from `n = 0`.
Can the full state have a smaller eventual period than `204`?
No. Suppose the rows had an eventual period `d`.
Then the starting outcomes would also have eventual period `d`.
But the starting sequence is purely periodic with least period `204`.
Any eventual period of a purely `204`-periodic sequence must be a multiple of its least period `204`.
(If `start(n+d) = start(n)` for all large `n`, add a multiple of `204` to make `n` large without changing its residue; then the equality spreads to every `n`. So `d` is a true period from `n = 0`, and `204` divides `d`.)
So `d ≥ 204`.
Since `204` itself is an eventual full-state period, the least eventual full-state period is `204` here.

Thus, for `k = 58`, both least periods are `204`.
But this equality is not automatic.

### A concrete case where the periods differ

Consider the supplementary fixed case `k = 53` with the same template at `A = 54`.
Here

    candidate p = 2(53) + 54 + 2 = 162,
    R = {0, 54, 108} mod 162.

The losing starting heaps are exactly the multiples of `54`:

    0, 54, 108, 162, 216, 270, 324, ...

So the least starting period is `54`, not `162`.
The reason is arithmetic: the residues `{0, 54, 108}` modulo `162` are exactly the multiples of `54`.
The set repeats with shift `54`.
The full-state certificate, however, uses displacement `162` from `t = 0`:

    Q_0, ..., Q_52  =  Q_162, ..., Q_214.

So the full-state period `162` is three times the least starting period `54`.
This example is checked in `verify_examples.py` as EX-B4.
It is the concrete warning behind the original repository's rule:
**do not assume the least starting period is a full-state period.**
A certificate must search for a row window that actually repeats.

In the supplementary `A = 14`, `k = 13` certificate, the full-state displacement is `210 = 5 × 42`, while the least starting period is `14`.
That case is outside the simplified main scope; see [supplementary/REGIME_CERTIFICATES.md](supplementary/REGIME_CERTIFICATES.md).

## 8. Rigorous proof

### Lemma B1: Window repetition

**Statement.**
Fix `k` and `m`.
Suppose integers `p ≥ 1` and `t ≥ 0` satisfy

    Q_(t + i) = Q_(t + p + i)    for every i = 0, 1, ..., k − 1.

Then

    Q_(n + p) = Q_n    for every n ≥ t.

**Proof.**
The given `k` equalities are the base case: they cover `n = t, t + 1, ..., t + k − 1`.

We now use strong induction on `n ≥ t + k`.
Assume `Q_(j + p) = Q_j` for every `j` with `t ≤ j < n`.
We prove `Q_(n + p) = Q_n`.

Since `n ≥ t + k ≥ k`, Theorem A's recurrence gives

    A_n   = { r in {1, ..., k} : r is in Q_(n − r) },
    A_(n+p) = { r in {1, ..., k} : r is in Q_(n + p − r) }.

For each `r = 1, ..., k`, the index `n − r` satisfies

    t ≤ n − k ≤ n − r ≤ n − 1 < n.

So the induction hypothesis gives

    Q_(n − r + p) = Q_(n − r).

That is exactly `Q_(n + p − r) = Q_(n − r)`.
So the membership test for `r` is the same in `A_(n + p)` and in `A_n`.
Hence `A_(n + p) = A_n`.

Now apply Theorem A1 to both rows.
Because `A_(n + p) = A_n`, the interval formula gives

    Q_(n + p) = Q_n.

This completes the strong induction and proves the lemma. ∎

### Lemma B2: Starting-position bridge

**Statement.**
Fix `k` and `m`, and suppose Lemma B1 holds with `t` and `p`.
Then the starting-position sequence has period `p` for every `n ≥ t + k`.
If a `p`-periodic formula matches the exact starting outcome for every

    0 ≤ n ≤ t + k + p − 1,

then it matches the starting outcome for every `n ≥ 0`.

**Proof.**
First take any `n ≥ t + k`.
For each `r = 1, ..., k`, the index `n − r` is at least `t`.
By Lemma B1, `Q_(n − r + p) = Q_(n − r)`.
Also `n + p ≥ k`, so both heaps allow all removals `1, ..., k`.
Therefore

    A_(n + p) = { r in {1, ..., k} : r in Q_(n + p − r) }
              = { r in {1, ..., k} : r in Q_(n − r) }
              = A_n.

The start is P exactly when `A` is empty, so

    start(n + p) = start(n)    for every n ≥ t + k.

This proves the first claim.

For the second claim, let `F(n)` be the proposed `p`-periodic formula.
We assume `F(n) = start(n)` for every `0 ≤ n ≤ t + k + p − 1`.
Take any `n > t + k + p − 1`.
Divide `n − (t + k)` by `p`:

    n = (t + k) + a p + r,    with a ≥ 1 and 0 ≤ r < p.

Put `n' = (t + k) + r`.
Then `n'` is in the checked range `[t + k, t + k + p − 1]`, and `n = n' + a p`.
Repeated use of `start(q + p) = start(q)` for `q ≥ t + k` gives

    start(n) = start(n').

Because `F` has period `p`,

    F(n) = F(n').

The finite check gives `F(n') = start(n')`.
Hence `F(n) = start(n)`.
For `n < t + k`, the finite check covers `n` directly.
So `F(n) = start(n)` for every `n ≥ 0`. ∎

### Proof of Theorem B for `k = 58`

We use exact integer arithmetic.
The script `simplified/verify_examples.py` recomputes the rows and starts with an independent direct solver.
The repository script `methodology/theorem_B/verify_theorems_ab.py` performs the same checks and also cross-checks with a Sprague–Grundy solver.

The certificate facts for `k = 58` are:

1. **Window.** `t = 58`, `p = 204`.
   For every `i = 0, 1, ..., 57`:

       Q_(58 + i) = Q_(262 + i).

   This is an exact equality of 58 sets of previous removals.
   The verifier checks it with integer bit masks, and the simplified verifier checks it with sets.

2. **Bridge.** `t + k + p − 1 = 58 + 58 + 204 − 1 = 319`.
   For every `n = 0, 1, ..., 319`:

       start(n) is P  ⇔  n mod 204 ∈ {0, 86, 145}.

   This is checked by the exact direct solver.

By Lemma B1 with `t = 58`, `p = 204` and `k = 58`, the rows satisfy `Q_(n + 204) = Q_n` for every `n ≥ 58`.
By Lemma B2, the starting formula holds for every `n ≥ 0`.
This proves the formula for `k = 58`.

### Proof of least period for `k = 58`

We show that no `d` with `1 ≤ d ≤ 203` is a period of the starting sequence.

The losing residue set is

    R = {0, 86, 145} mod 204.

Suppose a shift by `d` fixes `R`, with `1 ≤ d ≤ 203`.
The shift `x ↦ x + d (mod 204)` has no fixed residue because `d ≠ 0 (mod 204)`.
Every orbit of this shift has the same length.
The orbit length divides the size of `R`, which is `3`.
Since there is no fixed residue, the orbit length is not `1`; hence every orbit has length `3`.
So `R` is a single orbit of length `3`:

    R = {x, x + 68, x + 136} mod 204,

because `204 / 3 = 68`.
Since `0` is in `R`, this set is `{0, 68, 136}`.
But `R = {0, 86, 145}`.
Contradiction.

Therefore no smaller positive shift fixes `R`.
The least positive period of the starting sequence is `204`.

### General `k` from 58 to 78

For general `k` in `58 ≤ k ≤ 78`, put `p = 2k + 88` and `R_k = {0, 86, k + 87}`.

The numbers are ordered:

    0 < 86 < k + 87 < 2k + 88 = p,

because `k ≥ 58` gives `k + 87 ≥ 145 > 86`, and `k + 87 < 2k + 88` is clear.
So `R_k` has exactly three residues modulo `p`.

Suppose a nonzero shift fixes `R_k`.
By the same orbit argument, the orbit length is `3`, so `3` divides `p` and

    R_k = {0, p/3, 2p/3}.

The smallest positive element of `R_k` is `86`.
So `p/3 = 86`, which means `p = 258`.
But for `58 ≤ k ≤ 78`,

    p = 2k + 88 ≤ 2(78) + 88 = 244 < 258.

Contradiction.
Equivalently, `p/3 ≤ 244/3 < 86`.
So `p = 2k + 88` is the least positive starting period for every `k` in the range.

For each such `k`, the repository script finds an exact window start `t` and checks the bridge.
The values are:

| `k` range | window start `t` | bridge end `t + k + p − 1` | certificates |
|---|---|---|---|
| 58 | 58 | 319 | 1 |
| 59 | 59 | 323 | 1 |
| 60 | 59 | 326 | 1 |
| 61 | 59 | 329 | 1 |
| 62 | 59 | 332 | 1 |
| 63 | 58 | 334 | 1 |
| 64 | 59 | 338 | 1 |
| 65 to 78 | 0 | `3k + 87` (282 to 321) | 14 |

All 21 certificates are stored in `data/certificates/theorem_B_audit.csv` and checked by `verify_theorems_ab.py`.
The full 21-row table also appears in the original manuscript `paper/theorems/theorem_B.tex`.
The simplified package does not need the full table in its main guide; the representative case and the certificate file carry the argument.

## 9. Why the result matters

1. **It validates Theorem A on a real case.**
   The interval recurrence is not only a proof device.
   It computes the exact rows and starts used in the certificate.

2. **It proves an infinite statement from a finite check.**
   The bridge and window lemmas turn finitely many exact computations into an all-`n` theorem.
   This is a clean example of a computer-assisted proof with a symbolic induction step.

3. **It shows why a finite streak is not a proof.**
   The template `T(k, A)` with `A = 86` is true for `k = 58, ..., 78`, but it fails just outside this range:

   - at `k = 57`, it first fails at `n = 58`: the template predicts N, but start `58` is P;
   - at `k = 79`, it first fails at `n = 492`: the template predicts P (because `492 mod 246 = 0`), but start `492` is N.

   Both failures are checked in `verify_examples.py` as EX-B5.
   Without the window and bridge proof, even a long list of matching values would not exclude a later failure.

4. **It separates full-state periodicity from starting-position periodicity.**
   The `k = 53`, `A = 54` example shows that a full-state period (`162`) can be larger than the least starting period (`54`).
   A correct certificate must check the repeated window itself.

5. **It states its own boundary honestly.**
   The theorem holds for 21 fixed values of `k`.
   It does not claim a uniform formula for all `k`.
   The constants `86` and `88` are not explained by a uniform symbolic proof in the original repository or in this package.

## 10. Limitations

- The theorem covers only `k = 58, ..., 78` with `m = 1`.
  It does not prove the formula for `k = 57`, `k = 79`, or any other `k`.
- The proof is computer-assisted for each fixed `k`.
  It is not a parameter-uniform symbolic proof.
- The finite certificate depends on the correctness of the exact solver.
  The repository reduces this risk with three independent implementations (interval recurrence, direct legal-move solver, Sprague–Grundy solver), but a coding error is still a logical assumption of the computer-assisted proof.
- The theorem does not explain why the constants `86` and `88` appear, or why the range stops at `78`.
- A starting-position period need not be the least full-state period.
  For these 21 values, the least starting period is `2k + 88`; the `k = 58` certificate also proves that its least full-state period is `204`.
  In general, the full-state least period can be a multiple of the starting period.
- The theorem says nothing about `m ≠ 1`.

## 11. Worked examples in this package

- **EX-B1:** losing starts for `D(58, 1)` up to `800`, gap pattern, residues.
- **EX-B2:** the repeated 58-row window, specific rows, bridge end `319`.
- **EX-B3:** least-period proof for `k = 58`.
- **EX-B4:** full-state period vs starting period for `k = 53`, `A = 54`.
- **EX-B5:** boundary failures at `k = 57` and `k = 79`.

All five are in [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) and are checked by `simplified/verify_examples.py`.

## 12. Practice questions

Full questions and answers are in [PRACTICE_QUESTIONS.md](PRACTICE_QUESTIONS.md), Part C.
Short version:

1. For `k = 58`, is `n = 290` losing? Is `n = 300` losing?
   (Answer: `290 mod 204 = 86`, so yes; `300 mod 204 = 96`, so no.)
2. What is the first losing heap greater than `500`?
   (Answer: `553`, since `553 mod 204 = 145`.)
3. Why is `204` the least period for `k = 58`?
   (Answer: a smaller shift would have to cycle the three residues with step `204/3 = 68`, but the smallest positive residue is `86`.)
4. Why does the bridge for `k = 58` end at `319`?
   (Answer: `t + k + p − 1 = 58 + 58 + 204 − 1 = 319`.)
5. What does the failure at `k = 79`, `n = 492` teach us?
   (Answer: a template can match for many values and still fail later; only a proof such as the window+bridge argument settles all `n`.)

## 13. Verification

Run from the repository root:

```sh
python simplified/verify_examples.py
```

It checks the `k = 58` certificate, the least-period condition, both boundary failures, and the `k = 53` comparison with its own direct solver.
The original repository's 21-parameter verifier is:

```sh
python methodology/theorem_B/verify_theorems_ab.py
```

It regenerates `data/certificates/theorem_B_audit.csv` and `theorem_B_audit.json`, and it cross-checks every row and start against the independent Sprague–Grundy solver.
See [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) for the actual results on this branch.
