# Mathematical Foundations

This chapter contains the background needed to read the three retained theorems.
It uses high school algebra, sets, inequalities, and induction.
It does not assume a course in discrete mathematics or game theory.
Read the sections in order. Each later section uses earlier ideas.

## 1. How to use this chapter

Read this chapter with a pencil and paper.
For each definition, write a small example of your own.
Do not skip Section 4 (sets and rows), Section 6 (periodicity), or Section 8 (induction).
Theorem A depends on Sections 2 to 8.
Theorem B depends on Sections 6 and 7.
Theorem C depends on Sections 2, 4, 5, 8, and 10.

## 2. The game

We study a two-player counting game.
The players take turns.
There is one heap of counters.
The heap starts with `n` counters, where `n ≥ 0` is an integer.
On a move, the player removes `r` counters.
The number `r` must be an integer with `1 ≤ r ≤ n`.

Two fixed integers control the rules:

- `k ≥ 1` is the largest number of counters that one move can remove.
- `m ≥ 0` is the distance parameter.

So a move removes `r` counters with `1 ≤ r ≤ min(k, n)`.
Here `min(k, n)` means the smaller of `k` and `n`.

There is one extra rule when a previous move exists.
Suppose the previous move removed `s` counters.
Then the next removal `r` must also satisfy

    |r − s| > m.

The two vertical bars mean absolute value.
For example, `|4 − 7| = 3`.
The first move of the game has no previous-removal rule.
After the first move, every move must obey the distance rule.

A player who has no legal move loses.
This is called normal play.
The game cannot continue forever, because each move removes at least one counter.
So every play ends.

We call this game `D(k, m)`.
For example, `D(5, 1)` has `k = 5` and `m = 1`.
In `D(5, 1)`, a move `r` after `s = 3` must satisfy `1 ≤ r ≤ 5` and `|r − 3| > 1`.
The values `r = 2, 3, 4` fail the distance rule.
The values `r = 1` and `r = 5` pass.
So the legal next removals are `1` and `5`.

The original research also uses the universal game `D(∞, 1)`.
In that game there is no upper bound `k`: a move may remove any `r` with `1 ≤ r ≤ n`.
The distance parameter is fixed at `1`.
So after a previous removal `s`, the next removal `r` must satisfy `|r − s| > 1`.

## 3. Positions and outcomes

A position of the game must record two numbers:

- the number of counters still in the heap, `n`;
- the size of the previous removal, `s`, if a move has already happened.

We write the state as `(n, s)`.
The value `s` is an integer with `1 ≤ s ≤ k` in a finite game.
After removing `r` counters from `(n, s)`, the new state is `(n − r, r)`.
The heap size goes down, and the previous removal becomes `r`.

Some positions have no legal move.
For example, `(0, s)` has no counters, so it has no legal move for every `s`.
A state with no legal move is a losing state for the player whose turn it is.

We use two standard names:

- A **P-position** is a position in which the player about to move loses.
  "P" reminds us that the *previous* player wins.
- An **N-position** is a position in which the player about to move wins.
  "N" reminds us of the *next* player.

The two names are defined by this rule:

- `(n, s)` is a P-position if and only if every legal move from `(n, s)` leads to an N-position.
- `(n, s)` is an N-position if and only if at least one legal move from `(n, s)` leads to a P-position.

If there is no legal move, the first condition is true with no moves to check.
So a state with no legal move is a P-position.

The unrestricted start with `n` counters has no previous removal.
Call its outcome the **starting outcome**.
The start `n` is a P-position exactly when every legal first move leads to an N-position.
The start `n` is an N-position exactly when some legal first move leads to a P-position.

## 4. Sets, rows, and the two helper sets

We use sets to describe many states at once.
A set is a collection of objects.
For example, `{1, 2, 3}` is the set of the first three positive integers.
The notation `{1, ..., k}` means all integers from `1` to `k`.
The empty set is written `∅`; it has no elements.

For a fixed heap size `n`, define the **row**

    Q_n = { s in {1, ..., k} : (n, s) is a P-position }.

So `Q_n` lists every previous removal `s` that makes the state `(n, s)` losing.
The row `Q_n` is a subset of `{1, ..., k}`.
We also define the **P-reaching removal set**

    A_n = { r : 1 ≤ r ≤ min(k, n) and r is in Q_(n − r) }.

Read `r is in Q_(n − r)` in words:
after we remove `r` counters from heap `n`, the new state is `(n − r, r)`.
That state is a P-position exactly when its previous removal `r` belongs to the row `Q_(n − r)`.
So `A_n` is the set of removals that move to a P-position.

Two facts follow at once.

1. The unrestricted start `n` is a P-position exactly when `A_n = ∅`.
   If `A_n` is empty, no first move reaches a P-position, so every first move is bad.
   If `A_n` is not empty, the first player removes some `r in A_n` and wins.

2. For `n = 0`, there is no legal removal, so `A_0 = ∅`.
   Also `(0, s)` is terminal and P for every `s`, so

       Q_0 = {1, ..., k}.

A row is **full** when `Q_n = {1, ..., k}`.
A row is **empty** when `Q_n = ∅`.
A row is an **interval** when it contains every integer from some `a` to some `b`, and no other integers.
We write this as `[a, b] ∩ Z`, where `Z` is the set of integers.
For example, `[3, 5] ∩ Z = {3, 4, 5}`.

Warning: `Q_n` can be full even when `A_n` is not empty.
For example, in `D(3, 1)` at `n = 4`, we have `A_4 = {2}`.
The state `(4, s)` is P when `|2 − s| ≤ 1`, which holds for `s = 1, 2, 3`.
So `Q_4 = {1, 2, 3}` is full.
Theorem A says that `A_n = ∅` *implies* `Q_n` is full.
It does not say that only `A_n = ∅` can make `Q_n` full.

## 5. Intervals and inequalities

The distance rule uses absolute value.
For fixed integers `r`, `s`, and `m ≥ 0`, the inequality

    |r − s| ≤ m

means that `s` is not more than `m` away from `r`.
It is the same as

    r − m ≤ s ≤ r + m.

So the values of `s` that fail the rule `|r − s| > m` form an interval.
If we have several winning removals `r` in `A_n`, the state `(n, s)` is P only if the rule fails for every one of them.
That means `s` must be in every interval `[r − m, r + m]`.

The intersection of intervals is the set of numbers that lie in all of them.
For two intervals `[a, b]` and `[c, d]`, their intersection is

    [max(a, c), min(b, d)].

For several intervals, take the largest left endpoint and the smallest right endpoint.
If the largest left endpoint is greater than the smallest right endpoint, the intersection is empty.

Example: let `m = 1`, `A_n = {2, 4}`.
The two intervals are `[2 − 1, 2 + 1] = [1, 3]` and `[4 − 1, 4 + 1] = [3, 5]`.
Their intersection is `[max(1, 3), min(3, 5)] = [3, 3] = {3}`.

Example: let `m = 1`, `A_n = {2, 5}`.
The intervals are `[1, 3]` and `[4, 6]`.
Their intersection is `[4, 3]`, which is empty because `4 > 3`.

We also clip an interval to the allowed range `1 ≤ s ≤ k`.
Clipping means replacing `[a, b]` by

    [max(1, a), min(k, b)].

If the new left end is larger than the new right end, the clipped interval is empty.

A non-full interval that comes from this construction has at most `2m + 1` integers.
The reason is simple: its left end is at least `max(A_n) − m` and its right end is at most `min(A_n) + m`.
Since `max(A_n) ≥ min(A_n)`, the length is at most `(min(A_n) + m) − (max(A_n) − m) + 1 ≤ 2m + 1`.

## 6. Sequences and periodicity

A **sequence** is an ordered list of values, one for each index `n = 0, 1, 2, ...`.
For example, the starting outcomes form a sequence of P/N values.

A sequence `x_0, x_1, x_2, ...` is **eventually periodic** when there are integers `t ≥ 0` and `p ≥ 1` such that

    x_(n + p) = x_n for every n ≥ t.

The number `t` is a **preperiod start** (also called the preperiod).
The number `p` is a **period**.
The smallest positive period is called the **least period**.
If `t = 0`, the sequence is **purely periodic** or **periodic from the start**.

A sequence can be periodic with period `p` but have a smaller least period.
For example, `PNPNPN...` has period `2`, period `4`, and least period `2`.
The sequence `PNNNNN...` is not periodic from the start.
It becomes constant (period `1`) after `n = 1`.

We also use **residue classes**.
For an integer `p ≥ 1`, the notation `n mod p` means the remainder when `n` is divided by `p`.
The remainder is an integer in `{0, 1, ..., p − 1}`.
For example, `290 mod 204 = 86`, because `290 = 204 + 86`.

A set `R` of residues in `{0, 1, ..., p − 1}` gives a **p-periodic binary rule**:

    x_n = 1 exactly when (n mod p) is in R.

For example, with `p = 204` and `R = {0, 86, 145}`:
`x_0 = 1`, `x_86 = 1`, `x_145 = 1`, `x_204 = 1`, `x_290 = 1`, and `x_n = 0` for other residues.
This rule repeats every `204` steps for every integer `n ≥ 0`.

We must keep two different period questions apart.

- A **starting-position period** is a period of the sequence of starting outcomes.
- A **full-state period** is a period of the sequence of rows `Q_n`.
  A full-state period means `Q_(n + p) = Q_n` for every `n` after some point.

A full-state period is always a starting-position period after a short shift.
If the rows repeat every `p` steps from some point, then the starting outcomes (which depend on `k` rows) also repeat every `p` steps from a slightly later point.
The reverse is not true in general.
A starting-outcome sequence can have a smaller period than the full state.
Theorem B explains this difference with a concrete example.

## 7. Finite memory, functions, and the pigeonhole principle

A **function** takes an input and produces exactly one output.
A **deterministic** rule is a rule that always gives the same output for the same input.

For fixed `k` and `m`, the row `Q_n` is determined by the previous `k` rows.
Here is why.
To build `A_n`, we only need to know whether `r` is in `Q_(n − r)` for `r = 1, ..., min(k, n)`.
For `n ≥ k`, these are exactly the `k` rows `Q_(n − 1), ..., Q_(n − k)`.
Then `Q_n` is built from `A_n` by the set rule of Section 4.
So there is a deterministic function `F` with

    (Q_(n − k), ..., Q_(n − 1)) ↦ Q_n    for every n ≥ k.

A **window** of length `k` is an ordered list of `k` consecutive rows:

    W_n = (Q_n, Q_(n + 1), ..., Q_(n + k − 1)).

Once `n ≥ 0`, the next window `W_(n + 1)` is determined by `W_n`.
To see this, the new row in `W_(n + 1)` is `Q_(n + k)`.
It uses `Q_(n + k − 1), ..., Q_n`, which are exactly the rows in `W_n`.

The **pigeonhole principle** says:
if more than `M` objects are placed into `M` boxes, then some box receives at least two objects.
Equivalently, if a sequence takes values in a finite set of size `M`, then two terms must be equal.

Each row `Q_n` is a subset of `{1, ..., k}`.
There are at most `2^k` such subsets.
A window contains `k` rows, so there are at most

    (2^k)^k = 2^(k²)

possible windows.
If two windows `W_i` and `W_j` are equal, with `i < j`, then the period is `p = j − i`.
Because the successor rule is deterministic, the next windows are equal too:

    W_(i + 1) = W_(j + 1), W_(i + 2) = W_(j + 2), ...

By induction, all later windows match.
So all later rows repeat with period `p`.

## 8. Induction and strong induction

**Mathematical induction** proves a statement for every integer `n ≥ n_0` in two steps.

- Base case: prove the statement for the starting value or values.
- Induction step: assume the statement for `n`, and prove it for `n + 1`.

**Strong induction** allows a stronger assumption.
To prove a statement for every `n ≥ n_0`:

- Base case: prove the statement for every `n` from `n_0` up to some `N_0` (or for the needed small values).
- Induction step: assume the statement for every `j` with `n_0 ≤ j < n`, and prove it for `n`.

Theorem A uses induction on the number of steps after two windows repeat.
Theorem C uses strong induction on the heap size `n`.
The base values `r(0), ..., r(9)` are computed directly in Lemma C3.
The induction base cases for the row-shape claim are `n = 5, ..., 9`, and the induction step starts at `n = 10`.
The small rows `Q_0, ..., Q_4` are used in the base computation and in the small-child case of Lemma C4.

Induction needs a clear starting point.
A formula that is true for `n = 10, 11, 12, ...` is not proved for smaller `n` by the induction step alone.
The base values must be stated and checked.

## 9. Modular arithmetic, residues, and cyclic shifts

Fix an integer `p ≥ 1`.
The numbers `0, 1, ..., p − 1` are the possible remainders modulo `p`.
We can add remainders modulo `p`: for example, `(200 + 10) mod 204 = 6`.

A **shift** by `d` sends a residue `r` to `(r + d) mod p`.
A set `R` of residues is fixed by the shift `d` when the shift maps `R` onto itself.

A useful fact about shifts:

> If a nonzero shift fixes a set `R` of three residues modulo `p`, then the shift moves the three residues in one cycle of length three.

Why?
A shift by `d` has no fixed residue unless `d ≡ 0 (mod p)`.
So every residue in `R` moves to a different residue in `R`.
The orbits (cycles) of the shift all have the same length.
That length must divide `|R| = 3`.
A nonzero shift cannot have cycle length `1`, so every cycle has length `3`.
Thus `R` is one cycle:

    R = {x, x + p/3, x + 2p/3} (mod p).

In particular, `3` must divide `p`.
This fact is the whole idea behind the least-period proof of Theorem B.

## 10. Binary values and max

A **binary value** is either `0` or `1`.
For a binary value `x`, the expression `1 − x` flips the value:

- if `x = 0`, then `1 − x = 1`;
- if `x = 1`, then `1 − x = 0`.

For two binary values `a` and `b`, `max(a, b)` is `1` when at least one of `a, b` is `1`.
It is `0` only when both are `0`.
So

    1 − max(a, b) = 1 exactly when a = b = 0.

We use `r(n)` for the binary row indicator of the universal game:

    r(n) = 1 if Q_n is not empty, and r(n) = 0 if Q_n is empty.

The values `r(0), ..., r(9)` are the base values `1, 1, 1, 1, 1, 0, 1, 0, 1, 1`.
They are computed directly from the rules in Theorem C.

A common mistake is to read `r(n) = 1` as "heap `n` is a losing starting position".
That is wrong.
`r(n) = 1` only says that *some* previous removal `s` makes the state `(n, s)` a P-position.
It says nothing about the unrestricted start with `n` counters.
Theorem C explains this difference with examples.

## 11. Optional: Sprague–Grundy values

The original code uses **Sprague–Grundy values** as an independent check.
You do not need them for any proof in this package.

For a finite game, the Sprague–Grundy value `g(position)` is a nonnegative integer.
It is defined by

    g(position) = mex { g(next position) : next position is reachable in one legal move },

where `mex` means the smallest nonnegative integer that is not in the set.
A position is a P-position exactly when its Sprague–Grundy value is `0`.
This gives a second way to compute P/N outcomes, different from the direct set recursion.
The repository verifiers compare the direct set solver, the interval recurrence, and the Sprague–Grundy solver.
When all three agree on a finite range, that is strong computational evidence for the implementation.
It is not a substitute for a proof.

## 12. Symbol glossary

| Symbol | Meaning |
|---|---|
| `k` | Maximum removal in `D(k, m)`; `k ≥ 1`. |
| `m` | Distance parameter in `D(k, m)`; `m ≥ 0`. A move after `s` needs `|r − s| > m`. |
| `n` | Number of counters in the heap; `n ≥ 0`. |
| `s` | Size of the previous removal; `1 ≤ s ≤ k` in `D(k, m)`. |
| `r` | Size of the current removal; `1 ≤ r ≤ min(k, n)`. |
| `D(k, m)` | The finite game with parameters `k` and `m`. |
| `D(∞, 1)` | The universal game: any `1 ≤ r ≤ n`, distance `1`. |
| `(n, s)` | State with heap `n` and previous removal `s`. |
| `P`, `N` | Losing, winning position for the player about to move. |
| `Q_n` | Row: set of `s` for which `(n, s)` is P. |
| `A_n` | Set of removals `r` with `1 ≤ r ≤ min(k, n)` and `r` in `Q_(n − r)`. |
| `[a, b] ∩ Z` | Integers from `a` to `b`; empty if `a > b`. |
| `W_n` | Window `(Q_n, ..., Q_(n + k − 1))` of `k` rows. |
| `t`, `p` | Preperiod start and period. |
| `a mod p` | Remainder of `a` after division by `p`. |
| `r(n)` | Universal row indicator: `1` if `Q_n` is not empty, else `0`. |
| `max(a, b)` | Larger of `a` and `b`. |
| `∞` | Infinity; in `D(∞, 1)` it means there is no upper bound on `r` other than `r ≤ n`. |

## 13. Check your understanding

1. In `D(5, 2)` with previous removal `s = 3`, list the legal next removals.
   (Answer: none. Both `1` and `5` are at distance `2`, and the rule needs strictly more than `2`.)
2. Write `|r − s| ≤ m` without absolute value.
   (Answer: `r − m ≤ s ≤ r + m`.)
3. Why is the unrestricted start `n` a P-position exactly when `A_n = ∅`?
   (Answer: a first move is winning exactly when it reaches a P-position; `A_n` is the set of such moves.)
4. Is `Q_0` empty? Why or why not?
   (Answer: no. `(0, s)` has no legal move, so it is P for every `s in {1, ..., k}`.)
5. Give an example where `Q_n` is full but `A_n` is not empty.
   (Answer: `D(3, 1)`, `n = 4`, `A_4 = {2}`, `Q_4 = {1, 2, 3}`.)
6. How many windows of `k` rows exist at most?
   (Answer: `2^(k²)`.)
7. What does `r(1) = 1` say, and what does it not say?
   (Answer: it says some previous removal `s` makes `(1, s)` P; it does not say that the starting heap `1` is P. The start `1` is N.)
