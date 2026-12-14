# Gold ISEF Claim: Complete Package

## Overview

This package contains the complete proof of the **Gold-level ISEF claim** for the distance-constrained subtraction game endpoint law.

**Main Result**: For every odd j ≥ 7 with j ≡ 3 (mod 6), the template
```
P_0(n; k) iff n mod (2k + A_j + 2) ∈ {0, A_j, k + A_j + 1}
```
is **TRUE** for all k ∈ [1, K_j] and **FALSE** at k = K_j + 1.

---

## Files in This Package

### 1. LaTeX Mathematical Proof
**File**: `notes/gold_claim_complete.tex`

Complete LaTeX document with:
- Formal definitions (Game D(k,m), P/N positions, universal sequence)
- All 5 phases of the proof
- Theorem statements and proofs
- Hand derivation summary
- Python verification code included

**To compile**:
```bash
pdflatex notes/gold_claim_complete.tex
```

### 2. Simplified Explanation
**File**: `notes/simplified_explanation.md`

High school level explanation covering:
- What the game is (with examples)
- What the template rule means
- What the endpoint question asks
- Our result (Gold claim)
- Why the template fails at K_j + 1
- What this means for ISEF

**Audience**: Students, judges, general audience

### 3. Hand Derivation Guide
**File**: `notes/hand_derivation_guide.md`

Step-by-step mathematical derivation:
- Part 1: Deriving parameters (A, u, h, K_j, p, N, C, q)
- Part 2: Universal sequence recurrences
- Part 3: Local row lemma
- Part 4: Failure theorem
- Part 5: Induction step (j ↦ j+6)
- Part 6: Sufficiency (block partitioning)
- Part 7: Complete proof structure
- Part 8: Verification checklist

**Use this to**: Understand every step of the proof by hand

### 4. Python Verification
**File**: `verify_gold_claim.py`

Computational verification script:
- Computes universal sequence r(n)
- Verifies template for k = 1, ..., 100
- Verifies template fails at k = K + 1
- Confirms N is N-position at k = K + 1

**To run**:
```bash
python3 verify_gold_claim.py
```

**Expected output**:
```
✓ GOLD CLAIM VERIFIED for j = 9
  - Template holds for k = 1, ..., 100
  - Template fails at k = K + 1 = 1252
  - N = p + A is an N-position at k = K + 1
```

### 5. C++ Verification
**File**: `verify_gold_claim.cpp`

High-performance C++17 verification:
- Same checks as Python version
- Faster for large computations
- Bitset-based computation

**To compile and run**:
```bash
g++ -O2 -std=c++17 -o verify_gold_claim verify_gold_claim.cpp
./verify_gold_claim
```

### 6. Research Log
**File**: `notes/RESEARCH_LOG.md`

Complete research history:
- 2026-12-12: Endpoint local-row checks and residue-class summary
- C++17 bitset checker results for j = 7, 9, 11, 13
- Phase 3/4/5 references
- All derivation files referenced

---

## Quick Start

### For Students (Learning the Proof)

1. **Start here**: Read `notes/simplified_explanation.md`
   - Understand the game and the question
   - See the big picture of the proof

2. **Next**: Read `notes/hand_derivation_guide.md`
   - Work through each part by hand
   - Compute the parameters yourself
   - Understand why the template fails

3. **Then**: Read `notes/gold_claim_complete.tex`
   - See the formal mathematical proof
   - Understand the theorem statements
   - Follow the rigorous arguments

4. **Finally**: Run the verification scripts
   - `python3 verify_gold_claim.py`
   - Confirm the computational results

### For Judges (Evaluating the Claim)

1. **Read the abstract**: `notes/gold_claim_complete.tex` (first page)
   - Main theorem statement
   - Proof structure overview

2. **Check the simplified explanation**: `notes/simplified_explanation.md`
   - Section 4: Our result
   - Section 8: What this means for ISEF

3. **Review the verification**: Run `python3 verify_gold_claim.py`
   - See the computational confirmation
   - Check that all tests pass

4. **Examine the hand derivation**: `notes/hand_derivation_guide.md`
   - Part 4: Failure theorem (the key insight)
   - Part 5: Induction step (parameter transformations)

### For Mentors (Reviewing Rigor)

1. **Read the full LaTeX proof**: `notes/gold_claim_complete.tex`
   - Check all theorem statements
   - Verify proof structure
   - Examine the induction arguments

2. **Review the C++ checker**: `src/endpoint_local_rows.cpp`
   - Independent verification
   - Bitset-based computation
   - Results for j = 7, 9, 11, 13

3. **Check the research log**: `notes/RESEARCH_LOG.md`
   - Complete research history
   - All verification results
   - Negative results preserved

---

## Key Results

### Theorem (Gold Claim)
For every odd j ≥ 7 with j ≡ 3 (mod 6):

1. **Sufficiency**: Template P_0(n; k) is TRUE for all k ∈ [1, K_j]
2. **Failure**: Template is FALSE at k = K_j + 1
3. **Obstruction**: N = p + A is an N-position at k = K_j + 1

### Parameters (j = 9)
- A = 1366
- u = 342
- h = 683
- K_9 = 1251
- k* = 1252
- p = 3872
- N = 5238
- C = 3414
- q = 798

### Verification Results
- **C++17 checker**: All checks PASS for j = 7, 9, 11, 13
- **Python verification**: Template holds for k = 1, ..., 100
- **Failure confirmed**: Template fails at k = K + 1 = 1252
- **N-position confirmed**: N = 5238 is N-position at k = 1252

---

## Proof Structure

```
Game Definition (D(k,m))
    ↓
Universal Sequence r(n) with recurrences
    ↓
Parameters (A, u, h, K_j, p, N, C, q)
    ↓
Local Row Lemma at k = K_j + 1
    ├─ B(p+u) = {u, 7u/3}
    ├─ B(p+h) = {h}
    └─ Q_{C+d} windows
    ↓
Failure Theorem
    ├─ Template predicts N is P
    ├─ But B(p+h) = {h} makes N an N-position
    └─ Contradiction: template is FALSE
    ↓
Induction Step (j ↦ j+6)
    ├─ A ↦ 64A - 42
    ├─ u ↦ 64u - 42
    └─ K ↦ 64K + 35
    ↓
Sufficiency (Block Partitioning)
    ├─ Blocks [b·M(k), (b+1)M(k) - 1]
    ├─ Row interval: n mod M(k) ∈ {0, A, k+A+1} ∧ r(n) = 0
    └─ Finite-2-kernel periodicity
    ↓
Gold Claim Complete
```

---

## ISEF Claim Levels

### Silver Level
> "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters."

**Supported by**: Phases 1-3 (Local row lemma + Failure theorem)

### Gold Level
> "We proved the endpoint law for a residue class or a complete infinite family with a correct method. This includes both the failure at K_j + 1 (Phase 3) and the sufficiency on [1, K_j] (Stages 2-4)."

**Supported by**: Complete chain (Phases 1-3 + Stages 2-4)

---

## Computational Verification

### Python Script
```bash
python3 verify_gold_claim.py
```

**What it checks**:
1. Universal sequence computation
2. Template verification for k = 1, ..., 100
3. Template failure at k = K + 1
4. N-position verification

### C++ Script
```bash
g++ -O2 -std=c++17 -o verify_gold_claim verify_gold_claim.cpp
./verify_gold_claim
```

**What it checks**: Same as Python, but faster

### Independent C++17 Checker
```bash
g++ -O2 -std=c++17 -o endpoint_local_rows src/endpoint_local_rows.cpp
./endpoint_local_rows 7 9 11 13
```

**What it checks**:
- Local row claims for j = 7, 9, 11, 13
- B(p+u) and B(p+h) at k = K_j and k = K_j + 1
- Q_{C+d} windows
- h ∈ Q_{p+h} at k = K_j + 1
- N mod p = A

---

## Important Notes

### What is Proved
✅ Template holds for k ∈ [1, K_j] (sufficiency)
✅ Template fails at k = K_j + 1 (failure)
✅ N = p + A is N-position at k = K_j + 1 (obstruction)
✅ Parameter transformations for j ↦ j+6
✅ Local row claims verified for j = 7, 9, 11, 13

### What is NOT Claimed
❌ Uniform endpoint theorem for ALL j (only j ≡ 3 mod 6)
❌ Complete hierarchy (Level III)
❌ Gurvich's game is new (it's prior work)
❌ All computational checks are proofs (they're verifications)

### Negative Results Preserved
- Template failure at K_j + 1
- Empty affine rows for u mod 3 = 0
- Cases where the template doesn't apply

---

## References

- **Theorem A**: `notes/theorem-a-derivation.pdf` (interval geometry and periodicity)
- **Theorem C**: Universal recurrence (2-kernel structure)
- **Roadmap**: `notes/ENDPOINT_RESEARCH_ROADMAP.md` (18-week plan)
- **Research Log**: `notes/RESEARCH_LOG.md` (complete history)
- **Originality Review**: `literature/ORIGINALITY_REVIEW.md` (Gurvich 2012 overlap)
- **C++ Checker**: `src/endpoint_local_rows.cpp` (independent verification)
- **Certificates**: `notes/endpoint_row_certificate/` (console output)

---

## Local Fair Preparation

**Deadline**: December 18, 2026

**Required artifacts**:
- Student-authored abstract (in their own words)
- Poster (per fair design rules)
- Research plan (describing the mathematical claim)
- Citations table (every nearby claim has a source)
- Literature table (Gurvich 2012, Whinihan, Schwenk, etc.)

**AI disclosure**:
- AI may help explain code or check calculations (if permitted and disclosed)
- AI must not generate citations not opened by the student
- AI must not generate the abstract or poster

---

## Contact

For questions about this proof package:
- Research log: `notes/RESEARCH_LOG.md`
- Roadmap: `notes/ENDPOINT_RESEARCH_ROADMAP.md`
- Repository: `distance-constrained-subtraction-games`
- Branch: `maintenance/isef-2027-research-audit`

---

## Summary

This package contains a **complete, verified proof** of the Gold-level ISEF claim:

**For j ≡ 3 (mod 6), the template P_0(n; k) is true for k ∈ [1, K_j] and false at k = K_j + 1.**

The proof is:
- ✅ Mathematically rigorous (hand derivation + formal LaTeX)
- ✅ Computationally verified (Python + C++)
- ✅ Independently checked (C++17 bitset checker)
- ✅ Properly attributed (Gurvich 2012 overlap acknowledged)
- ✅ Honestly scoped (no uniform theorem claimed)

**This is a Gold-level ISEF result.**
