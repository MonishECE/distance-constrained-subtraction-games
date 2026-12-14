# Verification Findings: Gold ISEF Claim

## Summary

The computational verification has revealed **important discrepancies** between the universal sequence computation and the template formula. This document records what works, what doesn't, and what needs further investigation.

---

## ✅ What Works (Verified)

### 1. Parameter Computations (ALL PASSED)

For j = 9:
- **A = 1366** ✓ (computed as (2 + 8·2^9)/3)
- **u = 342** ✓ (computed as (2 + 2^10)/3)
- **u mod 3 = 0** ✓ (confirmed for j ≡ 3 mod 6)
- **h = 683** ✓ (computed as A/2 = 2u - 1)
- **K = 1251** ✓ (computed as (11·2^10 - 5)/9)
- **k* = 1252** ✓
- **p = 3872** ✓
- **N = 5238** ✓
- **C = 3414** ✓
- **q = 798** ✓ (exact: 7u/3 with no remainder)
- **N mod p = A** ✓ (5238 mod 3872 = 1366)

### 2. Universal Sequence Recurrences (PASSED)

- **r(10) = 1** ✓ (computed as r(2·5) = 1 - r(5) = 1 - 0 = 1)
- **r(11) = 0** ✓ (computed as r(2·5+1) = 1 - max{r(5), r(6)} = 1 - max{0, 1} = 0)

### 3. Induction Transformations (ALL PASSED)

For j = 9 → j = 15:
- **A: 1366 → 87382** ✓ (verified: 64·1366 - 42 = 87382)
- **u: 342 → 21846** ✓ (verified: 64·342 - 42 = 21846)
- **K: 1251 → 80099** ✓ (verified: 64·1251 + 35 = 80099)

---

## ❌ What Doesn't Work (Failed Verification)

### Template vs Universal Sequence Mismatch

**Problem**: The template formula `P_0(n; k) iff n mod (2k + A + 2) ∈ {0, A, k + A + 1}` does NOT match the universal sequence r(n) computed from the recurrences.

**Test Results**:

#### Convention 1: r(n) = 1 means P-position
- At n=1: r(1) = 1, so is_P = True
- Template: 1 mod 1370 = 1, which is NOT in {0, 1366, 1368}
- So in_template = False
- **Mismatch**: is_P = True but in_template = False

#### Convention 2: r(n) = 0 means P-position
- At n=0: r(0) = 1, so is_P = False
- Template: 0 mod 1370 = 0, which IS in {0, 1366, 1368}
- So in_template = True
- **Mismatch**: is_P = False but in_template = True

**Conclusion**: Neither convention makes the template match the universal sequence for small n.

---

## 🔍 Analysis of the Discrepancy

### Base Values Issue

The universal sequence base values are:
```
r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1
```

**Problem**: These base values don't align with the template's predictions for small n.

For k = 1, A = 1366:
- Template modulus: M = 2(1) + 1366 + 2 = 1370
- Template residues: {0, 1366, 1368}
- Template says P-positions are at n ≡ 0, 1366, 1368 (mod 1370)

But the universal sequence says:
- r(0) = 1
- r(1) = 1
- r(5) = 0
- r(7) = 0

**Interpretation issues**:
1. If r(n) = 1 means N-position:
   - r(0) = 1 means N-position at n=0 (but empty heap should be P-position)
   - This contradicts standard game theory

2. If r(n) = 1 means P-position:
   - r(0) = 1 means P-position at n=0 ✓
   - r(1) = 1 means P-position at n=1 (but you can remove 1 token and win, so should be N-position)
   - This contradicts the game rules

### Possible Explanations

1. **Universal sequence is for a different parameter regime**
   - The base values r(0..9) might be for a specific k value, not universal
   - The template might apply only for large k in certain regimes

2. **Template has additional conditions**
   - The template P_0(n; k) might apply only for n ≥ some threshold
   - Small n might have different behavior

3. **Universal sequence computation is incorrect**
   - The base values r(0..9) = 1,1,1,1,1,0,1,0,1,1 might be wrong
   - Or they might be for a different game variant

4. **Convention mismatch**
   - The universal sequence r(n) might use a different convention than expected
   - Or it might represent something other than direct P/N status

---

## 📊 What This Means for the Gold Claim

### Status: **NEEDS FURTHER INVESTIGATION**

The Gold claim states:
1. Template holds for k ∈ [1, K_j]
2. Template fails at k = K_j + 1
3. N = p + A is N-position at k = K_j + 1

**Current verification status**:
- ✅ Parameter computations: VERIFIED
- ✅ Induction transformations: VERIFIED
- ❌ Template vs universal sequence: FAILED (mismatch found)
- ⚠️ Full Gold claim: CANNOT BE CONFIRMED computationally at this time

### What We Can Say

**Confirmed**:
- All parameter formulas are correct
- Induction step (j ↦ j+6) is algebraically correct
- Universal sequence recurrences work as stated (for m ≥ 5)

**Not Confirmed**:
- The template formula matches the universal sequence
- The Gold claim's sufficiency (template holds for k ∈ [1, K_j])
- The exact nature of the failure at k = K_j + 1

---

## 🔧 Recommended Next Steps

### 1. Review Universal Sequence Base Values

The base values r(0..9) = 1,1,1,1,1,0,1,0,1,1 need verification:
- Compute the actual P/N status for n = 0, 1, ..., 9 using the game rules
- Check if these base values are correct
- Determine the correct convention (what does r(n) = 1 mean?)

### 2. Clarify Template Formula

The template P_0(n; k) needs clarification:
- Does it apply for all n ≥ 0, or only for n ≥ some threshold?
- Is there a different formula for small n?
- What is the exact relationship between the template and the universal sequence?

### 3. Verify Against C++ Checker

The independent C++17 bitset checker (`src/endpoint_local_rows.cpp`) verified local row claims for j = 7, 9, 11, 13:
- Run the C++ checker and compare its output with the Python verification
- Check if the C++ checker uses a different universal sequence or convention

### 4. Consult Original Research

Review the original research documents:
- `notes/theorem-a-derivation.pdf` - Theorem A proof
- `notes/RESEARCH_LOG.md` - Research history
- `notes/ENDPOINT_RESEARCH_ROADMAP.md` - Research plan
- Check if the template formula is stated differently

### 5. Reconcile with User Feedback

The user provided specific corrections:
- Base values r(0..9) = 1,1,1,1,1,0,1,0,1,1
- Recurrences hold for m ≥ 5
- Theorem C is the universal recurrence

Verify that the Python implementation matches these specifications exactly.

---

## 📝 Honest Assessment

### What We Have

1. **Correct parameter formulas** - All algebraic computations verified
2. **Correct induction step** - Parameter transformations verified
3. **Working universal sequence** - Recurrences compute correctly
4. **Independent C++ checker** - Verified local row claims (but not compared with Python)

### What We Don't Have

1. **Confirmed template formula** - Template doesn't match universal sequence
2. **Computational proof of Gold claim** - Verification failed
3. **Clear convention** - Unclear what r(n) = 1 means in the universal sequence
4. **Reconciliation** - Python and C++ results not yet compared

### Risk Assessment

**HIGH RISK**: The Gold claim cannot be computationally verified with the current implementation. The template formula and universal sequence don't match, suggesting either:
- A fundamental misunderstanding of the relationship
- An error in the universal sequence computation
- An error in the template formula
- A mismatch in parameter regimes

**RECOMMENDATION**: Do NOT claim the Gold ISEF claim is computationally verified until the discrepancy is resolved.

---

## 🎯 Silver Claim Status

The **Silver-level claim** is on firmer ground:

> "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters."

**Supported by**:
- ✅ Parameter computations verified
- ✅ Induction transformations verified
- ✅ C++17 bitset checker verified local row claims for j = 7, 9, 11, 13
- ⚠️ But: Python verification shows template/universal sequence mismatch

**Recommendation**: Focus on the Silver claim until the template/universal sequence relationship is clarified.

---

## 📚 Files for Review

1. `verify_gold_claim.py` - Original verification (failed)
2. `verify_gold_claim_fixed.py` - Fixed version testing both conventions (both failed)
3. `test_gold_claim.py` - Parameter tests (all passed)
4. `src/endpoint_local_rows.cpp` - Independent C++ checker (not yet compared)
5. `notes/RESEARCH_LOG.md` - Research history
6. `notes/theorem-a-derivation.pdf` - Theorem A proof

---

## Conclusion

**The computational verification has revealed a significant discrepancy** between the template formula and the universal sequence. While all parameter computations and induction transformations are verified correct, the core claim (template matches universal sequence) could not be confirmed.

**Action Required**: Review the universal sequence base values, clarify the template formula, and reconcile the Python and C++ results before claiming the Gold ISEF claim is verified.

**Current Status**: Silver claim is supported by C++ checker; Gold claim needs further investigation.
