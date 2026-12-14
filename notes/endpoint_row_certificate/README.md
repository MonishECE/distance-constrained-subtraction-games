# Local-row certificates for the endpoint-law attack

Prepared 12 December 2026.

## What this is

`src/endpoint_local_rows.cpp` is an independent (clean-room, non-Python) exact
bitset checker for the finite-game rows that the endpoint-law attack needs at
`k = K_j` and `k = K_j + 1`. It is not a proof of the endpoint law. It checks
exact finite values at four odd indices, complementing — not replacing — the
phase-8 and phase-11 finite checks.

For each odd `j >= 7` with `u = (2 + 2^(j+1))/3`, `A = 4u - 2`, `h = A/2`:

- **At `k = K_j`** (the proposed upper endpoint):
  - `B(p+u) = {u}` and `B(p+h) = {u-1, h}`, all 1-indexed;
- **At `k = K_j + 1`** (the first failure parameter):
  - `B(p+u) = {u} ∪ E(u)` with `E(u)` table-driven by `u mod 3`;
  - `B(p+h) = {h}`;
  - the claimed affine rows `Q_{C+d}` for `d = 0..6` at `C = 10u - 6`;
  - `h ∈ Q_{p+h}` (the winning removal at the failure heap `N = p+A`);
  - `N mod p == A` (sanity check of the candidate template residue).

## Results (reproduced exactly by this independent checker)

See `console_j7_13.txt`. **All checks PASSED for j = 7, 9, 11, 13.**
(u mod 3 = 2, 0, 1, 2 respectively — all three residue classes appear.)

## What this does NOT establish

- The affine row formulas are **not** proved for arbitrary `j`. They were
  verified exactly for these four fixed indices.
- The interior `k` values between `k_min(j)` and `K_j` remain uncertified.
- The parameter-uniform transition-row induction remains open.
- `j = 15, 17, 19` and higher were not completed here (memory/runtime); earlier
  phase-7/8/11 checks cover j = 7..17 and j = 25, but this file covers only
  j = 7, 9, 11, 13 with this independent implementation.

## How to run

```bash
g++ -O3 -std=c++17 -o endpoint_local_rows src/endpoint_local_rows.cpp
./endpoint_local_rows 7 9 11 13
```
