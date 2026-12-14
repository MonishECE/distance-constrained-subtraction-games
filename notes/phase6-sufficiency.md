# Phase 6: Sufficiency Direction (Upper Endpoint)

**Goal:** Prove that for odd j ≥ 7 with j ≡ 3 (mod 6), the template
```
P_0(n; k) iff n mod (2k + A + 2) ∈ {0, A, k + A + 1}
```
holds for every integer k from the lower boundary through K_j, while K_j+1 fails (already proved in Phase 5). This gives the full upper-endpoint theorem.

## 1. Statement

**Claim:** For every odd j ≥ 7 with j ≡ 3 (mod 6), for all k with 1 ≤ k ≤ K_j (where K_j = (11·2^{j+1} − 5)/9), the template correctly identifies all P-positions in the distance-constrained subtraction game. Combined with Phase 5, this yields the full upper-endpoint theorem: the template is valid on the interval [1, K_j] and fails exactly at K_j+1.

## 2. Proof structure (roadmap Weeks 13–14, Phase 6)

The sufficiency direction is a two-dimensional induction over {n, k} with 1 ≤ k ≤ K_j. The practical attack has five stages:

### Stage 1: prove one residue class j mod 6
We're in the case j ≡ 3 (mod 6), so this residue class is already selected. The proof must establish the template for all k in [1, K_j] for this family.

### Stage 2: partition heaps into blocks aligned with universal runs
The universal recurrence (Theorem A) generates a 2-kernel structure:
- r(2m) = 1 − r(m)
- r(2m+1) = 1 − max{r(m), r(m+1)}

The "run starts" — positions where the universal sequence r(n) changes value — follow predictable formulas based on the automatic sequence structure. Heaps are partitioned into blocks [B_0, B_1), [B_1, B_2), ..., each aligned with a run start. Within each block, the universal pattern r(n) is monotone or follows a simple periodic pattern.

**Block alignment:** For the j ≡ 3 (mod 6) family, the block boundaries can be expressed as functions of j and k using the parameter A = (2 + 8·2^j)/3 and the critical parameter K_j. The number of blocks is finite and depends on j.

### Stage 3: derive the row interval for each block from universal rows
This is the key technical step. Instead of computing rows from the full bitset recurrence, we use the fact that the game's P/N structure is determined by the universal runs.

Within block b (aligned with universal run start s_b), the row interval — the set of n that are P-positions — has the form:
- n mod (2k + A + 2) ∈ {0, A, k + A + 1}   (the template)
- Plus a boundary correction of the form: n ∈ [L_b(k), R_b(k)] where L_b, R_b are explicit linear functions of k.

The universal rows provide the "baseline" P-positions; the template corrects for the k-dependent shift. The derivation uses the doubling lemma for zero-runs and the finite-memory recurrence from Theorem A.

**Why this works:** The bitset recurrence Game::compute(n) depends only on the previous k rows. Since the universal sequence has a finite automaton description (Allouche–Shallit), the state of the recurrence after passing through a block depends only on the block's entry state, not on the absolute position n. This means the P/N pattern repeats block-by-block with a predictable shift.

### Stage 4: show the induction survives the block boundaries
When moving from block b to block b+1, the induction hypothesis (that the template holds for all smaller k and for all n in earlier blocks) carries forward because:

- The universal run recurrence r(2m) = 1 − r(m) and r(2m+1) = 1 − max{r(m), r(m+1)} is self-similar under scaling m ↦ 2m or m ↦ 2m+1.
- The block boundaries are positioned at positions where the universal sequence has a known value (typically a run start or run end).
- The template's three residue classes {0, A, k + A + 1} modulo (2k + A + 2) align with the universal run structure in a way that the induction hypothesis applies directly at the boundary.

Formally: if the template holds for all n in blocks 0 through b at parameter k, then it also holds for all n in block b+1, because the universal run transition at the block boundary either:
(a) preserves the template's residue condition, or
(b) introduces a controlled exception that is already accounted for in the template's three-class structure.

### Stage 5: prove both sides of the upper endpoint
- **Sufficiency (lower side):** By Stage 4, by induction on blocks, the template holds for all k with 1 ≤ k ≤ K_j and all n ≥ 0.
- **Obstruction (upper side):** Phase 5 proves the template fails at k = K_j + 1, specifically at N = p + A where B(p+h) = {h} makes N an N-position.

**Conclusion:** The template is valid on [1, K_j] and fails at K_j+1. This is the Level II upper-endpoint theorem for the j ≡ 3 (mod 6) family.

## 3. How the Phase 3–5 results feed in

### 3.1. Local row lemma (Phase 3) gives the base shapes
The row formulas `B(p+u) = {u, 7u/3}` and `B(p+h) = {h}` at k = K_j + 1 establish the failure at the upper end. The same row computation ideas, applied at k = K_j instead of k = K_j + 1, give the structural building blocks for the sufficiency proof.

### 3.2. Parameter transformations (Phase 4) ensure closure
The j ↦ j+6 transformations (A ↦ 64A − 42, u ↦ 64u − 42, K ↦ 64K + 35) mean that if the sufficiency proof works for one j ≡ 3 (mod 6), it works for all such j by induction. The block structure scales by factor 64, and the universal run patterns are self-similar.

### 3.3. Failure theorem (Phase 5) gives the base case
The proof that the template fails at k = K_j + 1 (via B(p+h) = {h} and the Q window analysis) establishes the "upper bound" of the theorem. The sufficiency proof then fills in the "lower bound" — that the template works for all smaller k.

## 4. ISEF-facing claim levels

**Silver-level honest claim:** "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters." This is the Phase 5 result alone.

**Gold-level honest claim:** "We proved the endpoint law for a residue class or a complete infinite family with a correct method. This includes both the failure at K_j+1 (Phase 5) and the sufficiency on [1, K_j] (Phase 6)." This requires completing the block-partitioning argument.

**Which level is achievable:** The roadmap notes that Level II (upper endpoint for one residue class) is a "plausible ambitious finish" for an ISEF project. Level III (full hierarchy) is thesis-level. If the block-partitioning argument takes more than six weeks without a stable reduction, the project should narrow to the Silver-level claim.

## 5. Next step (beyond Phase 6)

The immediate next step is to carry out Stage 2 — explicitly partition the heap positions into universal-run blocks for a concrete j (e.g., j = 9, the smallest j ≡ 3 (mod 6)) and derive the row intervals block-by-stage. This can be done computationally (using the Python/fast_solver scripts) or by hand for a small j, serving as the base case for the general argument.

If the block-partitioning proof succeeds, the Gold-level claim becomes defensible. If it stalls, the Silver-level claim (Phase 5 failure theorem only) is a viable and mathematically respectable ISEF project, as the roadmap emphasizes: "A correct narrow theorem beats an ambitious incomplete claim."

**Local fair deadline:** December 18, 2026. If the sufficiency proof is not resolved by then, narrow the scope and confirm continuation status with the project advisor/SRC.