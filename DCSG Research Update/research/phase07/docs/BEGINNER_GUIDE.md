# The game, explained from scratch (learning guide)

## 1. Rules and why memory matters

Two players share one heap of `n` counters. The maximum removal is `k`; the distance restriction is `m`. A player chooses an integer `r` between 1 and min(k,n). If the previous player removed `s`, the new removal also must satisfy `abs(r-s)>m`. On the very first turn there is no preceding removal. With normal play, having **no legal move** means losing.

Example: `n=10,k=5,m=1`, previous removal `s=2`. The five candidate removals are 1,2,3,4,5. Only `r=4,5` satisfy `abs(r-2)>1` (provided enough counters remain). A first player facing the same heap can choose any of 1,2,3,4,5.

A `P`-position is losing for the player about to move (assuming optimal play); an `N`-position is winning. We must keep `s` in the game state `(n,s)`: two heaps of equal size can have different legal moves after different preceding removals.

## 2. Exact recurrence

Let `Q_n` be the set of previous removals `s in {1,...,k}` for which `(n,s)` is a P-position. Let `A_n={r: 1<=r<=min(k,n), r in Q_(n-r)}` be *potential* P-reaching removals. A removal in `A_n` must also satisfy the previous-move distance restriction to be legal from a given `s`.

At `n=0`, `Q_0={1,...,k}`. A starting heap `n` is losing if and only if `A_n` is empty. If `A_n` is empty, every `(n,s)` is losing; otherwise the exact interval is

```
Q_n = [ max(1,max(A_n)-m), min(k,min(A_n)+m) ] ∩ integers.
```

If the lower endpoint exceeds the upper endpoint, the interval is empty. For `m=1` any non-full losing row has at most three integers.

## 3. A worked position sequence

Take `k=3,m=1`:

| n | A_n (potential winning removals) | Q_n (losing previous moves) | Initial n outcome |
|---|---|---|---|
| 0 | empty | {1,2,3} | P |
| 1 | {1} | {1,2} | N |
| 2 | {1,2} | {1,2} | N |
| 3 | {1,2,3} | {2} | N |
| 4 | {2} | {1,2,3} | N |

These values were cross-checked against the direct-state recurrence. Notice that `Q_4` is full even though the unrestricted start at `n=4` is winning: `Q_n` concerns positions *with a previous removal*, while the unrestricted start has none.

## 4. What each theorem says

- **A — structure:** every `Q_n` is full, empty or one consecutive interval. Because the next row depends on only the last `k` rows and there are finitely many configurations, outcomes eventually repeat for fixed parameters. It does not give the smallest period.
- **B — a concrete periodic family:** for `m=1` and every integer `58<=k<=78`, starting losing heaps have residues `0,86,k+87` modulo `2k+88`; an exact repeated k-row window plus induction verifies each fixed value. The k-range is finite, so this is NOT a symbolic theorem for all k.
- **C — universal game and hierarchy:** removing the per-move cap allows a binary recursion and a proved pattern of runs. It generates candidate parameter regimes. A large collection of parameter pairs is individually certified, but the closed-form upper endpoint is conjectural.

## 5. Vocabulary

* `Recurrence`: a value computed from earlier values.
* `Induction`: a base case followed by a rule proving the next case.
* `Eventually periodic`: repeats after a finite initial segment.
* `Least period`: shortest positive repeating step.
* `Certificate`: finite data whose correctness can be checked and then combined with a theorem (such as repeated-window induction) to establish an infinite statement for fixed parameters.
* `Counterexample`: a single case disproving a universal statement.
* `Uniform symbolic proof`: one argument valid for an infinite parameter family, not a separate computation for each parameter.
* `Affine law`: a formula linear in a variable, such as `p(k)=2k+88`.
* `Parameter regime`: a range of parameters sharing one formula.
