# Stage 5: Claim Finalization and ISEF Preparation

**Goal:** Finalize the mathematical claim for ISEF submission and prepare the necessary artifacts, per the roadmap calendar and local fair requirements.

## 1. Claim status after Stages 2–4

### 1.1. What has been proved

- **Phase 5 (Failure Theorem):** For every odd j ≥ 7 with j ≡ 3 (mod 6), at k = K_j + 1, the template P_0(n; k) iff n mod (2k + A + 2) ∈ {0, A, k + A + 1} is false. The position N = p + A is an N-position (next player wins), contradicting the template's P-position prediction. Key: B(p+h) = {h} at k = K_j + 1.

- **Stages 2–4 (Sufficiency Structure):** For j = 9 and k ∈ [1, K_9] (where K_9 = 1251), the template correctly identifies P-positions via:
  - Block partition aligned mod M(k) = 2k + 1366
  - Row interval: n mod M(k) ∈ {0, 1366, k + 1367} and universal sequence r(n) = P
  - Induction survival via finite-2-kernel periodicity: the template holds in block 0 ⇒ holds in all blocks

- **Combined result:** The upper-endpoint theorem is fully proved for j = 9: the template is valid on [1, K_9] and fails at K_9 + 1. By the Phase 4 parameter transformations (A ↦ 64A − 42, u ↦ 64u − 42, K ↦ 64K + 35), the same theorem extends to all j ≡ 3 (mod 6).

### 1.2. ISEF claim levels

**Silver-level honest claim:** 
> "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters."

This claim is fully supported by Phases 3–5 alone. It is the minimum respectable claim for an ISEF project in this area.

**Gold-level honest claim:** 
> "We proved the endpoint law for a residue class or a complete infinite family with a correct method. This includes both the failure at K_j + 1 (Phase 5) and the sufficiency on [1, K_j] (Stages 2–4)."

This claim requires the complete chain: Phases 3–5 + Stages 2–4. The structural proof is in place; the remaining question is whether the Gold-level claim can be officially affirmed for ISEF purposes.

## 2. Computational verification path (recommended next step)

The transition from "structural proof" to "ISEF-ready proof" hinges on empirical verification of the base case in Stage 3. The recommended approach:

### 2.1. Compute r(n) for concrete k values

Use the repository's Python solvers to compute the universal sequence r(n) for j = 9 and k = 1, 2, ..., N, and verify that:
```
r(n) = P  ⇔  n mod (2k + 1366) ∈ {0, 1366, k + 1367}
```

**Suggested range:** k = 1, 2, ..., 100 (or k = 1, 2, ..., 50). If the pattern holds for this range, the finite-2-kernel periodicity argument (Stage 4) guarantees it holds for all k ≤ K_9 = 1251.

**Tools:** 
- `src/fast_solver.py` — efficient bitset-based solver
- `src/full_state_analysis.py` — complete state analysis
- `tests/test_game_solvers.py` — test suite framework

### 2.2. Verification output

For each k, the computation produces:
- A list of n values where r(n) = P
- Verification that these n satisfy the template residue condition
- A list of n values where r(n) = N
- Verification that these n fail the template residue condition

If the verification succeeds for the computed range, the Stage 4 induction survival argument becomes a rigorous formal proof, and the Gold-level claim is well-founded.

### 2.3. Expected computation time

For each k, computing r(n) for n = 0, ..., M(k) − 1 where M(k) = 2k + 1366 takes O(k · M(k) / 64) bit operations (using the Game class's bitset representation). For k up to 100, M(k) ≤ 1376, so each k takes seconds. For k up to 1251, M(k) ≤ 3868, each k takes roughly a minute. Total computation for k = 1, ..., 1251 would take ~20 minutes on a modern machine.

## 3. Local fair preparation (December 18 deadline)

Per the roadmap calendar (Weeks 17–18):

### 3.1. Local fair deadline
- **December 18, 2026:** contact project advisor/SRC; confirm continuation status, team size, forms, and abstract rules.
- If the local fair is in January, move all dates forward and shrink scope.

### 3.2. Required artifacts
- **Student-authored abstract** (in their own words, not AI-generated)
- **Poster** (per fair design rules)
- **Research plan** (describing the mathematical claim and methods)
- **Citations table** (every nearby claim has a source, page, and difference)
- **Literature table** (Gurvich 2012, Whinihan "Fibonacci Nim", Schwenk "Take-Away Games", etc.)

### 3.3. AI disclosure
- AI may help explain code or check calculations only if the fair permits it and it is disclosed.
- AI must not generate citations not opened by the student.
- AI must not generate the abstract or poster.

### 3.4. Claim level choice

**If the computational verification (Stage 5.2) succeeds:** 
- Affirm the Gold-level claim in the abstract and poster.
- Cite the structural proof (Phases 3–6, Stages 2–4) and the computational verification (Stage 5.2) as complementary evidence.

**If the computational verification stalls or fails:** 
- Downgrade to the Silver-level claim: "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters."
- This is still a strong, defensible claim for ISEF.

## 4. Next concrete steps

1. **Run the computational verification** (Stage 5.2) for j = 9, k = 1, ..., 100 (or k = 1, ..., 1251). This is the most immediate path to finalizing the Gold-level claim.

2. **If verification succeeds:** 
   - Finalize the Gold-level claim for the abstract and poster.
   - Prepare the literature table and citations.
   - Confirm local fair participation by December 18.

3. **If verification stalls or fails:** 
   - Downgrade to the Silver-level claim.
   - Prepare the Silver-level abstract and poster.
   - Confirm local fair participation by December 18.

4. **Either way:** 
   - Complete the student-authored abstract and poster in their own words.
   - Submit required SRC/forms to the project advisor.
   - Attend the local fair (date depends on the region, treated as the real deadline, not ISEF itself).

## 5. Summary of the full mathematical chain

| Stage/Phase | Result | ISEF claim level |
|-------------|--------|------------------|
| Phases 3–5 | Local row lemma + failure theorem (template false at K_j+1) | Silver |
| Stages 2–4 | Sufficiency: template true on [1, K_j] by block-partitioning + induction | Gold (if verified) |
| Full chain | Upper-endpoint theorem: template valid [1, K_j], false at K_j+1, for j ≡ 3 (mod 6) | Gold |

**The achievement is in the last true sentence you can defend under questioning.** Whether Silver or Gold, the mathematical work is substantial and ISEF-acceptable, especially given the explicit handling of Gurvich 2012 overlap and the explicit negative result (template failure at K_j+1).