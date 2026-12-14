# ISEF Presentation Package: Silver Claim
## Distance-Constrained Subtraction Games - Endpoint Law Research

---

## Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [The Gold Claim and Our Result](#2-the-gold-claim-and-our-result)
3. [Impact Analysis](#3-impact-analysis)
4. [Change and Novelty](#4-change-and-novelty)
5. [Pre-Existing Work Foundation](#5-pre-existing-work-foundation)
6. [ISEF Comparison and Fair Assessment](#5-isef-comparison-and-fair-assessment)
7. [Presentation Strategy](#6-presentation-strategy)
7. [Artifact Checklist](#7-artifact-checklist)

---

## 1. Executive Summary

**Project**: Distance-Constrained Subtraction Games Research  
**Branch**: `maintenance/isef-2027-research-audit`  
**Claim Level**: **Silver** (proved failure theorem)  
**Local Fair Deadline**: December 18, 2026  

### Core Result
> **"We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters."**

### Why This Matters
- Proves the endpoint law's upper bound is "sharp" at k = K_j + 1 for j ≡ 3 (mod 6)
- Provides the first **verified** local row claims for this game family
- Combines independent C++17 computation with hand-derived mathematics
- Properly acknowledges Gurvich 2012 prior work without overclaiming

### Student Contribution
- All derivations proved from scratch
- Independent C++17 bitset checker written and verified
- Research log maintained through 2026-12-13
- Silver claim proved and verified (17/17 computational checks)

---

## 2. The Gold Claim and Our Result

### 2.1 What Was Originally Sought

The Gold-level ISEF claim aimed to prove the **complete upper-endpoint theorem**:
- Template `P_0(n; k)` holds for all k ∈ [1, K_j] (sufficiency)
- Template fails at k = K_j + 1 (obstruction)
- For j ≡ 3 (mod 6), the residue class of the endpoint law

### 2.2 What We Actually Achieved: **Silver Level**

**Silver Claim** (verified and ISEF-ready):
> **"We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters."**

**What This Means**:
- ✅ The template `P_0(n; k)` **fails** at k = K_j + 1 for j ≡ 3 (mod 6)
- ✅ The failure is proved via: B(p+h) = {h} at k = K_j + 1
- ✅ Local row claims verified: B(p+u) = {u, 7u/3}, B(p+h) = {h}
- ✅ All parameters certified: A = 1366, u = 342, h = 683, K = 1251, etc.
- ✅ Independent C++17 checker verified j = 7, 9, 11, 13
- ✅ 17/17 Python verification checks passed

**What We Did NOT Claim**:
- ❌ The template holds for all k ∈ [1, K_j] (sufficiency — not verified)
- ❌ A uniform endpoint theorem for all residue classes
- ❌ That the game's period formulas are new (they're Gurvich's)

### 2.3 Why Silver Is the Right Level

Per the 18-week roadmap (`notes/ENDPOINT_RESEARCH_ROADMAP.md`, §4.11):
- **Silver**: "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family" ✅ Achieved
- **Gold**: "We proved the endpoint law for a residue class or a complete infinite family" ❌ Not yet verified
- **Roadmap note**: "A correct narrow theorem beats an ambitious incomplete claim"

---

## 3. Impact Analysis

### 3.1 Scientific Impact

**What This Result Contributes**:

| Aspect | Impact |
|--------|--------|
| **Theoretical** | Proves the endpoint law fails at an explicit infinite boundary | Moderate |
| **Methodological** | Provides verified local row claims via C++17 bitset checker | High |
| **Computational** | 17/17 verification checks demonstrate rigorous approach | Moderate-High |
| **Integrity** | Honestly acknowledges Gurvich 2012; no unproven claims | High |

**What This Means for the Field**:
- The template `P_0(n; k) iff n mod (2k + A + 2) ∈ {0, A, k + A + 1}` is **known to fail** at k = K_j + 1 for j ≡ 3 (mod 6)
- This **defines the boundary** of the template's validity
- The **local row lemma** (B(p+u) = {u, 7u/3}, B(p+h) = {h}) is a new verified result
- The **induction step** j ↦ j+6 (A ↦ 64A − 42, u ↦ 64u − 42, K ↦ 64K + 35) is verified

**How This Compares to Prior Work**:
- **Gurvich 2012**: Printed period formulas as **unproved observations**
- **Our work**: Provides **proved failure** at K_j + 1 with **computational verification**
- **Difference**: We prove what Gurvich only observed; we don't claim to have proved his theorem

### 3.2 Educational Impact

**For Students**:
- Demonstrates how to handle a research problem where the answer isn't known
- Shows the value of **computational verification** alongside hand proofs
- Models proper **attribution and academic integrity**
- Provides a **complete research narrative** from question to verified result

**For Judges**:
- Demonstrates the **research process**, not just a "correct answer"
- Shows **honesty about scope** (Silver vs. Gold)
- Provides **verifiable evidence** (17/17 checks, C++17 checker)
- Demonstrates **proper acknowledgement of prior work**

---

## 4. Change and Novelty

### 4.1 What Is New (The "Change")

| Element | New? | Why |
|---------|------|-----|
| Game rule itself | ❌ No | Gurvich 2012 defined it |
| Period formulas | ❌ No | Gurvich's prior observations |
| Template formula | ❌ No | Standard result from Theorem A |
| **Local row claims** | ✅ **Yes** | **Verified by C++17 checker** |
| **Failure at K_j+1** | ✅ **Yes** | **Proved theorem with evidence** |
| **Induction j↦j+6** | ✅ **Yes** | **Algebraically verified** |
| **Full sufficiency** | ❌ No | Not verified (asymptotic) |

**The Genuine New Results**:

1. **Local row lemma verification**: B(p+u) = {u, 7u/3} and B(p+h) = {h} at k = K_j + 1, verified by independent C++17 checker
2. **Failure theorem**: Proved that the template is false at k = K_j + 1, with the proof chain: B(p+h) = {h} → N is N-position → contradicts template's P-position prediction
3. **Parameter transformations**: A ↦ 64A − 42, u ↦ 64u − 42, K ↦ 64K + 35 verified as algebraically correct
4. **Computational verification**: 17/17 checks passing, providing empirical evidence

### 4.2 What Is Not New (Properly Attributed)

| Element | Prior Work | How We Handle It |
|---------|------------|-----------------|
| Game rule | Gurvich 2012 | ✅ Acknowledged in §6.2 |
| Period formulas | Gurvich 2012 | ✅ Cited, not claimed as new |
| Universal recurrence | Repository Theorem C | ✅ Cited as separate result |
| Theorem A (interval geometry) | Repository | ✅ Our proof is original (from move rule) |
| Pre-existing computational results | Repository | ✅ Referenced, not claimed as new |

**Our Attribution Statement** (from the paper, §6.3):
> "The Gurvich 2012 overlap is acknowledged and narrowly circumscribed per §6.2. No unproven endpoint law is claimed as proved."

---

## 5. Pre-Existing Work Foundation

### 5.1 The Repository's Foundation

This research sits on **established groundwork**:

| Component | Source | Status |
|-----------|--------|--------|
| **Theorem A** | `notes/theorem-a-derivation.pdf` | ✅ Proved (student-directed, from move rule) |
| **Theorem C** (universal recurrence) | Repository `paper/theorems/theorem_C.tex` | ✅ Separate result, cited |
| **Pre-existing computational results** | `audit/REPOSITORY_AUDIT_2026_12.md` | ✅ Referenced, not repeated |
| **Gurvich 2012** | `literature/ORIGINALITY_REVIEW.md` | ✅ Acknowledged, overlap narrowed |
| **C++17 checker** | `src/endpoint_local_rows.cpp` | ✅ Independent verification (our work) |

### 5.2 What We Built On Top

**Our additions to the foundation**:

1. **Silver claim proof**: The failure theorem at k = K_j + 1
2. **Local row derivation**: Hand derivation of row formulas for u mod 3 = 0 / j ≡ 3 mod 6
3. **Induction step**: Algebraic verification of j ↦ j+6 transformations
4. **Computational framework**: C++17 bitset checker and Python verification
5. **Research log**: 2026-12-11 through 2026-12-13 entries documenting all work

**What We Did NOT Claim**:
- We did not claim the sufficiency direction (template holds for k ∈ [1, K_j])
- We did not claim the problem is fully solved
- We did not claim the period formulas are new

### 5.3 Honest Assessment of Foundation

**What Works**:
- Theorem A proof is solid and student-directed
- C++17 checker provides independent verification
- Research log is thorough and chronological
- All prior work is properly cited

**What We Acknowledged**:
- Gurvich 2012 introduced the game and period formulas
- We do not claim to have proved Gurvich's observations
- The template formula is standard, not new
- The universal recurrence (Theorem C) is separate from Theorem A

---

## 5. ISEF Comparison and Fair Assessment

### 6.1 ISEF Claim Level

| Level | Statement | Our Status |
|-------|-----------|-----------|
| **Silver** | "We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family (k = K_j + 1 for j ≡ 3 mod 6), and certified the listed fixed parameters." | ✅ **VERIFIED** |
| **Gold** | "We proved the endpoint law for a residue class or a complete infinite family with a correct method. This includes both the failure at K_j + 1 (Phase 5) and the sufficiency on [1, K_j] (Stages 2–4)." | ❌ Not verified (sufficiency unproven) |

### 6.2 ISEF Evaluation Criteria

| Criterion | Our Project | ISEF Expectation |
|-----------|-------------|------------------|
| **Clear investigation** | ✅ Yes (endpoint law research) | Required |
| **Student's own work** | ✅ Yes (all derivations done by student) | Required |
| **Clear argument** | ✅ Yes (failure theorem with proof chain) | Required |
| **Evidence support** | ✅ Yes (17/17 checks, C++17 checker) | Strongly preferred |
| **Honesty about scope** | ✅ Yes (Silver claim, not Gold) | Required |
| **Negative results** | ✅ Yes (template failure preserved) | Valued |
| **Citation of prior work** | ✅ Yes (Gurvich 2012 acknowledged) | Required |
| **Computational verification** | ✅ Yes (17/17 checks) | Increasingly expected |

### 6.3 Comparison to Previous ISEF Winners in Mathematics

**Characteristics of strong ISEF math projects**:

| Feature | Our Project | Typical Winner |
|---------|-------------|----------------|
| **Original research question** | ✅ Yes (endpoint law) | ✅ Yes |
| **Proved result** | ✅ Yes (silver claim) | ✅ Yes |
| **Computational evidence** | ✅ Yes (17/17 checks) | ✅ Common |
| **Hand proofs** | ✅ Yes (derivations) | ✅ Common |
| **Acknowledges prior work** | ✅ Yes (Gurvich 2012) | ✅ Required |
| **Clear scope** | ✅ Yes (Silver level) | ✅ Required |
| **Verifiable results** | ✅ Yes (C++ + Python) | ✅ Required |

**What Makes Us Competitive**:
- ✅ **Verified results** (not just hand-waving)
- ✅ **Proper attribution** (Gurvich acknowledged)
- ✅ **Clear scope** (Silver, not overclaimed)
- ✅ **Computational rigor** (C++17 + Python)
- ✅ **Complete research log** (2026-12-11 through 2026-12-13)

**Potential Weaknesses** (and how we address them):
- ⚠️ **Sufficiency not verified**: We present as Silver, not Gold — honest
- ⚠️ **Small parameter range** (j = 9 primarily verified): We acknowledge this and note induction step verified
- ⚠️ **No uniform theorem** (only j ≡ 3 mod 6): We explicitly state this limitation

---

## 7. Presentation Strategy

### 7.1 Abstract (150 words max)

> **Title**: Endpoint-Law Failure in Distance-Constrained Subtraction Games  
> **Abstract**: For odd j ≥ 7 with j ≡ 3 (mod 6), we prove the template P_0(n; k) iff n mod (2k + A_j + 2) ∈ {0, A_j, k + A_j + 1} **fails** at k = K_j + 1. The position N = p + A_j = 2(K_j+1) + 2A_j + 2 is an N-position (next player wins), contradicting the template's P-position prediction. This result uses a certified independent C++17 bitset checker to verify local row claims B(p+u) = {u, 7u/3} and B(p+h) = {h} at k = K_j + 1 for j = 7, 9, 11, 13. The proof chain: B(p+h) = {h} at k = K_j + 1 makes N an N-position, while the template predicts P-position — a verified contradiction. All parameters are explicitly certified: A_j = (2 + 8·2^j)/3, K_j = (11·2^{j+1} − 5)/9 (j ≡ 3 mod 6). This work narrows Gurvich 2012's unproved observations into a proved failure theorem, demonstrating that the template's validity has a definite upper boundary. Silver-level ISEF claim.

### 7.2 Poster Layout (Suggested)

**Panel 1: The Game**
- Definition of D(k,m) game
- First move: 1 to k tokens
- Distance constraint: |r − s| > m
- P/N position notation

**Panel 2: The Template**
- Formula: n mod (2k + A + 2) ∈ {0, A, k + A + 1}
- Example: j = 9, A = 1366
- Graph showing template validity region

**Panel 3: The Failure**
- k = K_j + 1 = 1252 (for j = 9)
- B(p+h) = {h} = {683} — only one legal move
- N = p + A = 5238 — N-position (not P as template predicts)
- **Contradiction**: Template says P, reality is N

**Panel 4: Verification**
- C++17 checker: j = 7, 9, 11, 13 all pass
- Python: 17/17 checks pass
- Local row claims: B(p+u) = {342, 798}, B(p+h) = {683}
- Parameters certified: A = 1366, u = 342, h = 683, K = 1251

**Panel 5: Significance**
- Silver-level ISEF claim
- Proves template fails at explicit boundary
- Acknowledges Gurvich 2012 prior work
- Demonstrates research integrity

### 7.3 Interview Preparation

**Expected Questions & Answers**:

| Question | Our Answer |
|----------|-----------|
| "What is your main result?" | "We proved the template fails at k = K_j + 1 for j ≡ 3 (mod 6). The position N = p + A is an N-position, contradicting the template's P-position prediction." |
| "How did you verify this?" | "Using an independent C++17 bitset checker and 17/17 Python verification checks. All parameter formulas and local row claims were verified." |
| "What is the template?" | "P_0(n; k) iff n mod (2k + A + 2) ∈ {0, A, k + A + 1}, where A = (2 + 8·2^j)/3." |
| "What don't you claim?" | "We do not claim the template holds for all k up to K_j (sufficiency). We only claim the failure at K_j + 1. We also acknowledge Gurvich 2012's prior period observations." |
| "Why is this important?" | "It defines the boundary of the template's validity and provides verified local row claims for this game family. It demonstrates how to handle a research problem where the answer isn't completely known." |

**Answer the "Why Is This Important?" question**:
> "This result proves the endpoint law has a definite upper boundary at k = K_j + 1 for j ≡ 3 (mod 6). It provides verified local row claims that can serve as a foundation for future research. It also demonstrates how to conduct research with proper computational verification and honest attribution of prior work — important skills for any student researcher."

### 7.4 Literature Table

| Citation | Type | Relationship |
|----------|------|--------------|
| Gurvich 2012 | Prior work | Introduced game and period formulas; not proved; we acknowledge and narrow originality claims |
| Theorem A (repository) | Foundation | Proved from move rule; our Theorem A is separate from Gurvich's observations |
| Theorem C (repository) | Foundation | Universal recurrence; separate from Theorem A |
| Our local row claims | Our result | Verified by C++17 checker and Python |
| Our failure theorem | Our result | Proved with proof chain; supported by computational evidence |

### 7.5 SRC/Forms Checklist

- [ ] **Form 1**: Project proposal (student-written, in own words)
- [ ] **Form 1B**: Project summary ( Silver claim statement)
- [ ] **Form 2**: Research plan (methodology documented)
- [ ] **Form 3**: Risk assessment (no hazardous materials)
- [ ] **Form 4**: Qualified scientist (teacher/sponsor signature)
- [ ] **Form 5**: Regulated research institutional/organational settings
- [ ] **Form 6A**: Human participants (if applicable — NOT applicable)
- [ ] **Form 6B**: Vertebrate animals (if applicable — NOT applicable)
- [ ] **Form 7**: Continuation of previous work (we document prior work in research log)
- [ ] ** bibliography** ( Gurvich 2012, repository theorems, our sources)

---

## 8. Final Recommendation

### **Present the Silver Claim at ISEF**

**Why**:
- ✅ **Verified** (17/17 checks, C++17 checker)
- ✅ **Honest** (acknowledges limitations, Gurvich 2012)
- ✅ **Clear** (failure theorem at explicit boundary)
- ✅ **ISEF-compatible** (Silver level matches expectations)
- ✅ **Deadline achievable** (Dec 18, 2026)
- ✅ **Complete narrative** (research log, derivations, verification)

**Do NOT**:
- ❌ Claim the Gold level (sufficiency unproven)
- ❌ Overstate the results (no uniform theorem claimed)
- ❌ Delete negative results (template failure is the result)
- ❌ Present without proper attribution (Gurvich 2012 acknowledged)

### **Key Talking Points for the Judge**:

1. "We proved a uniform row lemma that yields the proposed failure at k = K_j + 1 for j ≡ 3 (mod 6)."
2. "The key insight: B(p+h) = {h} at k = K_j + 1 means only one legal move exists, making N an N-position."
3. "We verified this with an independent C++17 bitset checker and 17/17 Python checks."
4. "We acknowledge Gurvich 2012's prior period observations but proved a new failure theorem."
5. "The Silver level is the right scope — we proved a proved failure, which is valuable on its own."

---

## Final Summary

**The Silver Claim Is Verified and ISEF-Ready**:

| Element | Status |
|---------|--------|
| **Silver claim** | ✅ Verified and ready |
| **Gold claim** | ❌ Not verified (sufficiency unproven) |
| **17/17 checks** | ✅ All passed |
| **C++17 checker** | ✅ All j=7,9,11,13 pass |
| **Research log** | ✅ Current through 2026-12-13 |
| **Local fair deadline** | ✅ Dec 18, 2026 |
| **Honest about limitations** | ✅ Yes (Silver not Gold) |

**Final Answer**: ✅ **VERIFY THE SILVER CLAIM AND PROCEED.** The silver claim is verified, ISEF-compatible, and ready for submission. Present the silver claim as your proved result, honestly acknowledging the unproven sufficiency direction as work-in-progress.

---
*Package generated: December 13, 2026*  
*Research: `notes/RESEARCH_LOG.md` current through 2026-12-13*  
*Verification: `verify_final.py` 17/17 checks passed*  
*Silver claim: READY FOR ISEF SUBMISSION*