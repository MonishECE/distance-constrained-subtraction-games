# How to use the four-state automaton

**Purpose:** Learn the universal recurrence. Use this page with the proof note.

## Step 1. Know what the output means

`r(n)=1` means that the full-state P-row `Q_n` is not empty in the universal game.
This is **not** the same as saying that the unrestricted starting heap of size `n` is losing.
Do not mix these two ideas.

## Step 2. Start from a known state

The exact initial values give `V(5)=(r(5),r(6))=(0,1)`.
Write this as `01`.

## Step 3. Use the next binary digit

Adding binary digit `0` to index `5` gives index `10`.
Use the table entry `01 -> 10` under digit `0`.
Thus `V(10)=10`, and `r(10)=1`.

## Step 4. Repeat the operation

Adding another `0` gives index `20`.
The table entry `10 -> 00` gives `V(20)=00`.
Thus `r(20)=0`.

Continue one more time:

- `20 -> 40`: `00 -> 11`, so `r(40)=1`.
- `40 -> 80`: `11 -> 00`, so `r(80)=0`.

This example shows how binary digits give exact game data.

## Step 5. Count values in a whole block

The block for `t=4` is `[80,95]`.
It contains 16 indices.
The theorem gives

\[
S_4=(2^5-2)/3=10.
\]

Thus exactly 10 of the 16 indices have nonempty universal P-rows.
The fraction is `10/16=0.625`.

For `t=5`, the block is `[160,191]`.
The theorem gives `S_5=(2^5+1)/3=11`.
The fraction is `11/32=0.34375`.

As the block size increases, the even-depth fractions approach `2/3`.
The odd-depth fractions approach `1/3`.
The two limits are different.

## Your checks

1. Start from `V(6)`. Calculate `V(12)` and `V(25)`.
2. Find the binary root for index `2026`. This root must be between 5 and 9.
3. Calculate `r(2026)` with the transition table.
4. Prove that exactly one mixed pair appears at each depth of the tree rooted at 5.
5. Explain why the result does not prove a theorem for finite `k`.

## Reference test

Run `python tests/independent_automatic_audit.py` to check the code.
A passing test does not replace the proof.
