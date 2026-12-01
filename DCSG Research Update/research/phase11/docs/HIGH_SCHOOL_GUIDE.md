# Student guide: Why the second losing heap has a simple formula

## Goal

We want to find the first two heaps where the starting player loses.

We already know how to find the first one. Call it `A`.

## Step 1: Use the first losing heap

If the heap has `A+1` counters, remove 1. This leaves `A` counters for the other player. The other player loses.

The same idea works for `A+2`, `A+3`, up to `A+k`. Thus these heaps are winning.

The second losing heap cannot occur before `A+k+1`.

## Step 2: Test the first possible heap

Set `M=A+k+1`. Assume the first player removes `r` counters.

The other player now has `A+d` counters, where `d=k+1-r`.

The other player wants to remove `d`. This would leave heap `A`.

This works if `|d-r|>1`. The rules do not permit equal or neighboring removal sizes.

## Step 3: Handle the difficult moves

Only one or two choices of `r` can make `|d-r|<=1`.

For these choices, look for a second move `q` near half of `A+d`. This move can reach another losing state.

The universal-game run hierarchy tells us when that smaller state is losing. We must also check that `q<=k` and `|q-r|>1`.

If we find such a `q` for all difficult moves, then every first move from `M` has a winning reply. Thus `M` is losing.

## Worked example: A=14, k=11

1. Heap 14 is losing.
2. Heaps 15 through 25 are winning. A player can leave 14.
3. The next possible losing heap is 26.
4. Assume the first player removes `r` counters.
5. The other player can remove `d=12-r` unless `r=6`.
6. If `r=6`, the remaining heap is 20. The other player removes 10. This leaves heap 10, a losing child for a previous removal of 10.
7. The move is legal because `|10-6|=4>1`.
8. Therefore heap 26 is losing. It is the second positive losing heap.

## What students should prove independently

1. Derive the formula `d=k+1-r`.
2. Show why `|r-d|<=1` leaves at most two choices of `r`.
3. Compute `Q_10(11)=[9,11]` from the row recurrence.
4. Check the reply of 10 counters from heap 20.
5. Explain why two losing heaps do not prove a repeating pattern.

Do not present a test result as a proof. Use the tests to find mistakes in your proof.

## New next step: why the third losing heap works in family 0

Once the second losing heap is `B=A+k+1`, the next `k` starting heaps are winning. Therefore the third loss cannot be before `A+2k+2`.

The new proof finds the winning replies at that first possible heap. The important full-state result is a diagonal row pattern after heap `A`:

`Q_(A+h) = [h-1,min(k,h+1)]`.

The first step is to prove that a central band of rows is empty. Two different removals lead to losing child states, and their sizes differ by more than two. No preceding removal permits both choices. The row is therefore empty.

The next step proves the diagonal pattern. Any removal other than `h` would need a child in that empty band or in a known universal zero-run. Thus only `h` can reach a losing child state.

At the proposed third losing heap, the other player uses a removal near three-quarters of `k+1`. That move reaches one of these diagonal losing rows. This completes the proof.

For the full derivation, read `docs/THIRD_LOSS_FAMILY0.md`. The third loss is now proved for every eligible group of family 0. The fourth loss and complete period are still open.
