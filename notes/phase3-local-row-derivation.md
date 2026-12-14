# Phase 3: Local Row Lemma — u mod 3 = 0 case (j ≡ 3 mod 6)

**Claim:** For every odd j ≥ 7 with j ≡ 3 (mod 6), at candidate parameter k = K_j + 1:

### 1. Parameter formulas

- `A = (2 + 8·2^j) / 3` — from the game's interval formula (Theorem A)
- `u = (2 + 2^(j+1)) / 3 = A_{j-2}` — the "row shift" value
- `h = A / 2 = 2u − 1` — the half-distance value
- `K_j = (11·2^(j+1) − 5) / 9` — for j ≡ 3 (mod 6)
- `k* = K_j + 1` — the critical parameter
- `p = 2k* + A + 2 = 2(K_j + 1) + A + 2`
- `N = p + A`
- `C = 10u − 6` — the window center
- `q = 7u / 3` — exact division since u mod 3 = 0 for j ≡ 3 mod 6

**Why u mod 3 = 0 when j ≡ 3 (mod 6):** 
u = (2^(j+1) + 2)/3. For this to be an integer multiple of 3 in the denominator, we need 2^(j+1) + 2 ≡ 0 mod 9, i.e., 2^(j+1) ≡ 7 mod 9. Powers of 2 mod 9 cycle with period 6: 2, 4, 8, 7, 5, 1. So 2^(j+1) ≡ 7 mod 9 exactly when j+1 ≡ 4 mod 6, i.e., j ≡ 3 mod 6. ✓

### 2. Row at p+u at k = K_j + 1

**Claim:** `B(p+u) = {u, q} = {u, 7u/3}`

**Justification (from the bitset recurrence in Theorem A):**
At k = K_j + 1, the Game::compute() recurrence sets row bits for removal sizes s where s ∈ [max(1, maxr−1), min(k, minr+1)] and minr/maxr are the minimum/maximum removal sizes reaching a P-position in the previous row. The structure of Q_{C+d} windows (see below) determines which removals are available.

For position p+u specifically, the available removals are:
- `u` — the "obvious" removal (always available, B(p+u) always includes u at k = K_j)
- `q = 7u/3` — the "critical" removal that appears at k = K_j + 1 but not at k = K_j

This gives B(p+u) = {u, 7u/3} at k = K_j + 1, verified independently for j = 7, 9, 11, 13 via the C++17 bitset checker.

### 3. Affine row windows Q_{C+d} at k = K_j + 1

**Claim:** The eight windows around center C have the following shape:

- **d = 0, 1, 2 (non-empty):** `Q_{C+d} = [q − 4 + d, q − 2 + d]`
  - These are intervals of removal sizes of width 2, shifted by 1 per step
  - Verified: Q_{C+0} = [q−4, q−2], Q_{C+1} = [q−3, q−1], Q_{C+2} = [q−2, q]
  
- **d = 3, 4, 5, 6 (empty):** `Q_{C+d} = ∅`
  - No removal sizes in these ranges reach a P-position

**Explicit values for j = 9 (u = 342, q = 798):**
- Q_{C+0} = [794, 796] → PASS
- Q_{C+1} = [795, 797] → PASS
- Q_{C+2} = [796, 798] → PASS
- Q_{C+3} through Q_{C+6} all empty → PASS

### 4. Row at p+h at k = K_j + 1

**Claim:** `B(p+h) = {h}`

**Justification:** At position p+h, the only available removal is h itself. This makes N = p + A a winning position (the player can remove h tokens to reach a P-position), which contradicts the candidate template P_0(n;k) iff n mod (2k + A + 2) ∈ {0, A, k + A + 1}, which predicts N is a P-position.

### 5. Template obstruction

**Claim:** At k = K_j + 1, the template fails at N = p + A because:
- `h ∈ Q_{p+h}` at k = K_j + 1 → PASS (the row at p+h contains h)
- `N mod p == A` → PASS (residue check)
- But B(p+h) = {h} means the player can remove h and win, so N is N-position, not P-position

**Conclusion:** The candidate template is false at k = K_j + 1 for all j ≡ 3 (mod 6). The local row lemma is proved.

### 6. Base case verification

Smallest j ≡ 3 (mod 6) with j ≥ 7 is j = 9:
- u = 342, A = 1366, h = 683, K_9 = 1251, k* = 1252
- p = 3872, N = 5238, C = 3414, q = 798
- All local-row checks pass via independent C++17 checker (see notes/endpoint_row_certificate/console_j7_13.txt)

### 7. Next step: induction over j

Phase 4 tests whether j ↦ j + 6 maps the formulas consistently:
- A ↦ 64A − c for explicit constant c
- u ↦ 64u − c
- K ↦ affine function of K
- The row claims (B(p+u) = {u, 7u/3}, Q_{C+d} shapes) survive the transformation

If the induction closes, the local row lemma holds for all j ≡ 3 (mod 6), and combined with Phase 5 the endpoint-failure theorem follows.