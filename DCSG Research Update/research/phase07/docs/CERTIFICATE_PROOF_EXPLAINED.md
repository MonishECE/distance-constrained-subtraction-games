# Why a finite certificate proves an infinite heap-size claim

This guide explains the proof method used in Theorems B and C.

## Step 1: Keep the full game state

Let `Q_n` contain the previous removals that make heap `n` losing.
A move amount `r` can reach a losing state when `r` belongs to `Q_(n-r)`.
The exact recurrence calculates `Q_n` from earlier rows.
For fixed `k`, it uses at most the preceding `k` rows.

## Step 2: Find a repeated window

Choose a candidate period `p`. Find a start `t` such that

\[
Q_{t+i}=Q_{t+p+i}\qquad(0\le i<k).
\]

The certificate must compare all `k` rows exactly.
A plot or a hash match alone is not sufficient.

## Step 3: Apply induction

The recurrence uses only the preceding `k` rows.
Therefore the repeated window makes every later row repeat after `p`.
This is mathematical induction. The proof works for all later heap sizes.

## Step 4: Check the starting positions

The first move has no previous-removal restriction.
The starting result depends on the child rows, so it also repeats after `p`
once the full `k`-row memory is in the periodic range.

Check the proposed residue rule for every heap size through

\[
0\le n\le t+k+p-1.
\]

This is the *bridge*. It connects the finite initial states to the
infinite periodic sequence.

## Example: Theorem B at k = 58

The reported data give `m=1`, `k=58`, `p=204`, and `t=58`.
The bridge ends at

\[
58+58+204-1=319.
\]

The independent code checks the 58 repeated rows and the starting
positions from `n=0` through `n=319`. It then applies the induction lemma.
The resulting rule is

\[
n\bmod204\in\{0,86,145\}.
\]

The rule is proved for every nonnegative heap size **for this k**.
It is not a symbolic formula for all possible values of `k`.

## What the new C++ replay adds

The C++ program repeats these checks independently for every one of the
10,323 listed parameter pairs. It does not read the published CSV to decide
whether a position is winning or losing.

This is an independent check of finite-parameter certificates.
It does not show that the same parameter family extends to every odd `j`.
