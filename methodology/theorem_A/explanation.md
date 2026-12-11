# Theorem A explained in ASD-STE100-inspired style

## What this theorem says

This theorem studies a two-player take-away game.

There is one heap of counters. The heap starts with `n` counters.

A move removes `r` counters. The value `r` must be at least 1. The value `r` must be at most `k`.

There is a previous-move rule. If the last move removed `s` counters, the next move `r` must satisfy `|r − s| > m`. The first move has no previous-move rule.

A player who cannot make a legal move loses. This is normal play.

The theorem makes two claims for any fixed `k ≥ 1` and `m ≥ 0`.

### Claim 1: every row has a simple shape

For each heap size `n`, look at the row `Q_n`. The row `Q_n` lists every previous move `s` that makes the state `(n,s)` a losing state.

The row `Q_n` is always one of three things:
- empty, or
- full (all values from 1 to `k`), or
- one interval of consecutive values.

More exactly, when `Q_n` is not full, it equals the integers from
`max(1, max(A_n) − m)` to `min(k, min(A_n) + m)`.

Here `A_n` is the set of removals `r` that move to a losing state.

Any row that is not full has at most `2m + 1` entries.

### Claim 2: the pattern repeats

For any fixed `k` and `m`, the sequence of rows repeats eventually.

This means there is a starting point `t` and a period `p` such that all rows after `t` repeat every `p` steps.

The starting-position P/N sequence also repeats eventually.

## Why the claims are true

### Claim 1 proof idea

A move `r` takes state `(n,s)` to a losing state exactly when `r` is in `A_n` and `|r − s| > m`.

So state `(n,s)` is losing exactly when every move in `A_n` fails the distance rule. That means `|r − s| ≤ m` for every `r` in `A_n`.

The inequalities `r − m ≤ s ≤ r + m` for all `r` in `A_n` overlap to form one interval. That interval is clipped to `1 ≤ s ≤ k`.

When `A_n` is empty, every `s` from 1 to `k` works, so the row is full.

### Claim 2 proof idea

Each row `Q_n` is a subset of `{1,...,k}`. So there are at most `2^k` row values.

Consider windows of `k` consecutive rows. There are finitely many such windows.

Once `n ≥ k`, the next row is determined by the previous `k` rows. So the successor window is a fixed function of the previous window.

By the pigeonhole principle, two windows must repeat. Once a window repeats, all later windows repeat by induction.

So the rows are eventually periodic.

The starting-position predicate depends on the previous `k` rows, so it inherits eventual periodicity.

## Why each hypothesis matters

### The rule is eventual, not pure

The pattern repeats after some point, not necessarily from `n = 0`.

Example: `k = 1`, `m = 0`. A move removes 1 counter. After a move of 1, another move of 1 is forbidden. But `k = 1`, so only 1 is allowed. So the player after a move of 1 is stuck.

Heap `n = 0`: no move. Losing. Starting position is P.

Heap `n = 1`: take 1. Opponent is stuck. Winning. Starting position is N.

Heap `n = 2`: take 1. Opponent is stuck. Winning. Starting position is N.

So starting positions are: P, N, N, N, ...

The pattern N repeats from `n = 1`, but `n = 0` is different. This shows why the theorem says "eventually periodic," not "periodic from the start."

### k must be at least 1

If `k = 0`, no removal is allowed. Every heap is losing. The interval formula does not apply because there are no moves.

### m must be at least 0

The distance rule `|r − s| > m` needs `m ≥ 0`. Negative `m` is not part of this game.

## What this theorem does not say

It does not give the least period. It does not give a formula for the period in terms of `k`. Those stronger claims need separate work.

## How to verify

Run `python src/verify_theorem_A.py`. It checks the interval recurrence against two independent methods for small `k` and `m`, and finds a repeated state window within the stated range.
