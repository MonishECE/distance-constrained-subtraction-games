# Phase 4: Induction Step j ↦ j+6

**Goal:** Verify that the local row lemma survives the transformation `j → j+6`, i.e., the formulas for A, u, K, and the row claims scale predictably.

## 1. Parameter transformations

Given the closed forms:
- `A_j = (2 + 8·2^j) / 3`
- `u_j = (2 + 2^{j+1}) / 3`
- For `j ≡ 3 (mod 6)`: `K_j = (11·2^{j+1} − 5) / 9`

### A_{j+6} = 64A_j − 42

```
A_{j+6} = (2 + 8·2^{j+6}) / 3
        = (2 + 8·64·2^j) / 3
        = (2 + 512·2^j) / 3

64A_j = 64·(2 + 8·2^j) / 3
      = (128 + 512·2^j) / 3

64A_j − A_{j+6} = (128 − 2) / 3 = 126 / 3 = 42
⇒ A_{j+6} = 64A_j − 42   with c = 42
```

**Verification:** j=9 → A_9 = 1366, A_15 = 64·1366 − 42 = 87424 − 42 = 87382.
Check: A_15 = (2 + 8·2^15)/3 = (2 + 8·32768)/3 = (2 + 262144)/3 = 262146/3 = 87382 ✓

### u_{j+6} = 64u_j − 42 (same constant c = 42)

```
u_{j+6} = (2 + 2^{j+7}) / 3
        = (2 + 128·2^j) / 3

64u_j = 64·(2 + 2^{j+1}) / 3
      = (128 + 128·2^j) / 3

64u_j − u_{j+6} = (128 − 2) / 3 = 126 / 3 = 42
⇒ u_{j+6} = 64u_j − 42
```

**Verification:** u_9 = 342, u_15 = 64·342 − 42 = 21888 − 42 = 21846.
Check: u_15 = (2 + 2^16)/3 = (2 + 65536)/3 = 65538/3 = 21846 ✓

### K_{j+6} = 64K_j + 35 (for j ≡ 3 mod 6)

```
K_{j+6} = (11·2^{j+7} − 5) / 9
        = (11·128·2^j − 5) / 9

64K_j = 64·(11·2^{j+1} − 5) / 9
      = (64·11·2·2^j − 320) / 9
      = (128·11·2^j − 320) / 9

64K_j − K_{j+6} = (−320 + 5) / 9 = −315 / 9 = −35
⇒ K_{j+6} = 64K_j + 35
```

**Verification:** K_9 = 1251, 64·1251 + 35 = 80064 + 35 = 80099.
Check: K_15 = (11·2^16 − 5)/9 = (720896 − 5)/9 = 720891/9 = 80099 ✓

## 2. Local row claims under j ↦ j+6

### B(p+u) transformation

At k = K_j + 1: `B_j(p_j + u_j) = {u_j, 7u_j/3}` (u mod 3 = 0 case)

At k = K_{j+6} + 1 = 64K_j + 35 + 1 = 64K_j + 36:

- p_{j+6} = 2(K_{j+6} + 1) + A_{j+6} + 2 = 2(64K_j + 36) + (64A_j − 42) + 2 = 128K_j + 72 + 64A_j − 40 = 128K_j + 64A_j + 32
- u_{j+6} = 64u_j − 42
- 7u_{j+6}/3 = 7(64u_j − 42)/3 = 448u_j/3 − 98

The claim is: `B_{j+6}(p_{j+6} + u_{j+6}) = {u_{j+6}, 7u_{j+6}/3}`

Since u_{j+6} = 64u_j − 42 and the entire game structure scales by factor 64 (the heap size, the removal options, the window positions), the bitset recurrence from Theorem A should preserve the relative shape: the row at the new p+u has the same two-element form {u_{j+6}, 7u_{j+6}/3}, with the Q_{C+d} windows shifted/scaled accordingly.

### Q_{C+d} window transformation

Recall: at k = K_j + 1, for u mod 3 = 0:
- Q_{C_j + d} = [q_j − 4 + d, q_j − 2 + d] for d = 0, 1, 2 (non-empty)
- Q_{C_j + d} = ∅ for d = 3, 4, 5, 6 (empty)
- where q_j = 7u_j / 3

For j+6: q_{j+6} = 7u_{j+6}/3 = 7(64u_j − 42)/3 = 448u_j/3 − 98

The window center C_{j+6} = 10u_{j+6} − 6 = 10(64u_j − 42) − 6 = 640u_j − 426

The relative window positions (q − 4 + d, q − 2 + d) should scale similarly: the new windows are at positions proportional to 64 × the old positions, offset by the constant shifts from the −42 and +35 transformations.

**Induction hypothesis:** If the local row lemma holds for j, and the parameter transformations close (A ↦ 64A − 42, u ↦ 64u − 42, K ↦ 64K + 35), then the lemma holds for j+6 by the self-similar structure of the bitset recurrence.

**Open issue:** A fully rigorous induction would need to verify that the bitset compute() recurrence, which depends on min/max set-bit positions from previous rows, preserves the two-element {u, 7u/3} shape under the j ↦ j+6 transformation. This requires checking that the window displacement patterns [q−4+d, q−2+d] and the empty windows [q−3..q−6] are invariant under the scaling.

## 3. Next step: Phase 5

Once the induction in Phase 4 is established, Phase 5 combines the local row lemmas into the endpoint-failure theorem:

1. Show r = u reaches a losing state (or another explicit removal does) at N = p + A
2. Show the template predicts N is P (via the residue N mod p = A)
3. Conclude the template is false at k = K_j + 1 for all j ≡ 3 (mod 6)

The achievement level: **Silver** (uniform row lemma yielding failure at one explicit infinite boundary family) or **Gold** (if the full hierarchy induction also succeeds).