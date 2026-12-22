# Originality Review

**Review date:** 22 December 2026, simplified branch `education/theorem-a-first`.
**Based on:** `literature/ORIGINALITY_REVIEW.md` (10 December 2026), a direct check of the RUTCOR 2012 report index, and a direct read of the archived Gurvich report (title, date, and Section 9 rule).
**Purpose:** honest scoping for student learning and fair preparation.
This is **not** a submission bibliography.
Students must find, read, and cite the original sources themselves.
AI must not write the fair citations.

## 1. Bottom line

1. **The game is not new.**
   Gurvich (2012), Section 9, uses the same rule `|n' − n''| > m` for two successive removals.
2. **Some formulas are prior observations.**
   The repository literature review reports that Gurvich printed four period formulas that match this project's `A = 14, k = 11`; `A = 22, k = 17`; and `A = 86, k = 58, 59` cases as computer observations, and explicitly said accurate proofs were not available.
3. **The strongest original contribution candidates are:**
   - the exact full-state interval classification (Theorem A1);
   - the universal row recurrence proved symbolically (Theorem C);
   - rigorous fixed-parameter proofs and exact certificates for the finite-game cases (for example Theorem B's 21 values);
   - later certified parameter ranges and boundary data (supplementary; finite certificates only).
4. **Standard background is not original:**
   P/N recursion, Sprague–Grundy values, finite-memory eventual periodicity, the pigeonhole argument, and automatic-sequence theory are established methods.
5. **The search is not exhaustive.**
   No exact earlier statement of the interval formula or the universal recurrence was located in the checked sources, but absence from a limited search is not proof of novelty.

## 2. Direct prior overlap: Gurvich 2012

**Source.**
Vladimir Gurvich, "On repetition-free subtraction games and vile-dopey integers", RUTCOR Research Report RRR 1-2012, Rutgers University, January 2012.

- RUTCOR 2012 report index: <https://rutcor.rutgers.edu/2012.html>
- Archived report: <https://web.archive.org/web/20120712175546id_/http://rutcor.rutgers.edu/pub/rrr/reports2012/01_2012.pdf>

**What was confirmed directly on 2026-12-22:**

- The report title, author, date, and report number match the citation above.
- Section 9 says: "One can introduce a positive integer parameter `m ∈ Z_(≥0)` and require `|n' − n''| > m`, where `n'` and `n''` are the numbers of stones taken by two successive moves."
- Section 9 reports computer experiments for `0 ≤ m ≤ 4` and `k ≤ 128`.
- The report says: "Let us note, however, that there are no accurate proofs that confirm these observations."

**What the repository literature review reports about the formulas:**

| Repository case | Gurvich's printed observation (per repository review) | Comparison |
|---|---|---|
| `k = 11, A = 14` | `P_12 = {0, 14 + 38a, 26 + 38a}` | Same period `38` and residues `{0, 14, 26}` |
| `k = 17, A = 22` | `P_18 = {58a, 22 + 58a, 40 + 58a}` | Same period `58` and residues `{0, 22, 40}` |
| `k = 58, A = 86` | `P_59 = {204a, 86 + 204a, 145 + 204a}` | Exactly Theorem B at `k = 58` |
| `k = 59, A = 86` | `P_60 = {206a, 86 + 206a, 146 + 206a}` | Exactly Theorem B at `k = 59` |

**Convention mapping.**
Gurvich's `P_k` allows removals `1, ..., k − 1`.
So Gurvich `P_(k+1)` corresponds to this repository's `D(k, 1)`.

**Caution about printed observations.**
The repository's literature review also records that Gurvich's printed `P_58` observation (corresponding to `D(57, 1)`) proposes period `361` and residues `{0, 58, 187, 245, 303}`, but an independent recurrence check found `n = 419` is winning although `419 ≡ 58 (mod 361)`.
There `A_419 = {29}`, and the state `(390, 29)` is losing.
This disproves that printed extrapolation, not a proved Gurvich theorem.
It shows why printed observations need proof and why this package classifies them as unproved.

**Other overlap in Gurvich's experiments:**

- For `m = 1`, Gurvich lists many small `k` values with `P_k = {0}` or arithmetic progressions `{ka}`.
  These are prior computational observations.
- Gurvich also reports `m = 2`, `m = 3`, and `m = 4` experiments.
  This is relevant to the excluded `m = 2` study: the general `m = 2` question is not untouched territory.

**What is not in Gurvich (as far as the checked pages show):**

- the exact row interval formula of Theorem A;
- the universal row indicator recurrence of Theorem C;
- a rigorous proof of the four displayed formulas;
- the 10,323 fixed-parameter certificates;
- the full interval classification and its proof.

**Effect on the project:**
Do not claim a new game, a new class of previous-move games, first observation of the displayed period formulas, or exhaustive novelty.
The defensible claim is about **proofs, structure, and certified ranges**, not about inventing the rule.

## 3. Related literature

The following entries are copied from the repository's verified literature review for student orientation.
Students must open the sources, check the page numbers, and write their own citations.

| Work | Stable source | Relevance and difference |
|---|---|---|
| Michael J. Whinihan, "Fibonacci Nim" (1963) | DOI <https://doi.org/10.1080/00150517.1963.12431541>; scan <https://www.fq.math.ca/Scanned/1-4/whinihan.pdf> | Previous move caps the next removal; losing heaps are Fibonacci numbers. Threshold memory, not a deleted distance band. |
| Allen J. Schwenk, "Take-Away Games" (1970) | DOI <https://doi.org/10.1080/00150517.1970.12431083>; scan <https://www.fq.math.ca/Scanned/8-3/schwenk-a.pdf> | Nondecreasing next-move caps; generalized Zeckendorf representations. Different move geometry. |
| Michael Zieve, "Take-Away Games" (1996) | <https://library.slmath.org/books/Book29/files/zieve.pdf> | Recurrences for linear functions of the previous move; prior dynamic-take-away framework. |
| Solomon W. Golomb, "A mathematical investigation of games of 'take-away'" (1966) | DOI <https://doi.org/10.1016/S0021-9800(66)80016-9> | Classical finite-subtraction-game periodicity and shift-register framework. Finite-memory periodicity is standard background. |
| Richard K. Guy and Cedric A. B. Smith, "The G-values of various games" (1956) | DOI <https://doi.org/10.1017/S0305004100031509> | Notes that previous moves can be built into a position; state augmentation is not new. |
| Urban Larsson and Simon Rubinstein-Salzedo, "Grundy values of Fibonacci nim" (2016) | DOI <https://doi.org/10.1007/s00182-015-0473-y>; <https://arxiv.org/abs/1410.0332> | Sprague–Grundy analysis for a previous-move game; not the distance-band formulas. |
| Urban Larsson and Indrajit Saha, "A brief conversation about subtraction games" (2025) | DOI <https://doi.org/10.1017/9781009565486.003>; <https://library.slmath.org/books/Book71/files/GONC6-02.pdf> | Survey of ordinary subtraction-game periodicity and long periods; no previous-move band. |
| Urban Larsson, Indrajit Saha, and Makoto Yokoo, "Subtraction games in more than one dimension" (2024) | DOI <https://doi.org/10.1016/j.tcs.2024.114775>; <https://arxiv.org/abs/2307.12458> | Row/column periodicity for fixed subtraction sets; no previous-move constraint. |
| Shenxing Zhang, "On the linearity of the periods of subtraction games" (2024) | DOI <https://doi.org/10.1016/j.tcs.2023.114350> | Period/preperiod behavior for ordinary subtraction games; affine-period comparison. |
| Jean-Paul Allouche and Jeffrey Shallit, *Automatic Sequences* (2003) | DOI <https://doi.org/10.1017/CBO9780511546563> | Standard finite-automaton framework for automatic sequences. Four-state automaticity is an application of established theory. |
| Elizabeth J. Kupin, "Subtraction Division Games" (2012) | <https://arxiv.org/abs/1201.0171> | Automatic Sprague–Grundy sequences for different legal moves. |
| Bastien Mignoty, Antoine Renard, Michel Rigo, and Markus A. Whiteland, "Automatic proofs in combinatorial game theory" (2025) | DOI <https://doi.org/10.1007/s00182-025-00953-3>; <https://orbi.uliege.be/handle/2268/323845> | Walnut-based automatic proofs for other games; related proof automation, not this recurrence. |
| Kai Liang, "A Finite Automaton Approach to Combinatorial Games" (2026, v2) | <https://arxiv.org/abs/2608.13273> | Outcome DFA searches for several games; recent preprint, no verified occurrence of our formulas. |

The full list, with notes about page-number differences, is in the original `literature/ORIGINALITY_REVIEW.md`.

## 4. OEIS checks

OEIS searches are not proofs of novelty.
No sequence was submitted or changed.

| Query | Result at the time of the repository review |
|---|---|
| Universal binary prefix `1,1,1,1,1,0,1,0,1,1,1,0,0,0,1,0,0,0,0,0,0,0,1,1,1,1,1` | No exact match; complement and initial-term variants also gave no match |
| Run starts `6,8,14,22,30,54,86,118,214` | No exact match; shortened queries through six terms gave none |
| Prefix `6,8,14,22,30` | Partial match to A187217 (toothpick additions); accidental, next term differs (`54` vs `22`) |
| Middle subfamily `22,86,342,1366,5462,21846,...` | Matches A047849, `a(n) = (4^n + 2)/3`; the constants are not new as an integer sequence |

## 5. Claim-by-claim assessment for the simplified scope

| Claim in the simplified package | Status | Assessment |
|---|---|---|
| Game rule `D(k, m)` with `|r − s| > m` | Prior work | Gurvich 2012, Section 9 (with parameter `m`); do not claim as new. |
| Eventual periodicity for fixed `k`, `m` (Theorem A3) | Standard method, specific row formulation | Finite-memory pigeonhole is standard background; the theorem is a clean specific proof, not a new phenomenon. |
| Exact full-state interval formula (Theorem A1) | Strong original candidate | No equivalent found in checked sources. Search not exhaustive. |
| Theorem B (21 fixed `k` values, `A = 86`) | Original proof/certificate candidate; formula partly prior | The printed `k = 58, 59` formulas appear as unproved observations in Gurvich (per repository review). The rigorous 21-value certificate and proof are contribution candidates. |
| Least-period argument for `2k + 88` | Original symbolic contribution candidate | Simple orbit argument; not located in checked sources. |
| Universal row recurrence (Theorem C) | Promising original candidate | No exact earlier statement located. Automatic-sequence machinery is established; further literature search is needed. |
| Run hierarchy (supplementary) | Proved extension | Plausible contribution; not in the main simplified scope. |
| 10,323 fixed-pair interval certificates (supplementary) | Finite computer-assisted dataset | Plausible proof/dataset contribution; uniform statement open. |
| Endpoint law, Silver claim, Gold claim | Unproved/conjectural | Internal claims; historical documents overstate proof status; excluded from main scope. Do not present as theorem. |
| `m = 2` extension | Partial/computational | Gurvich already reports `m = 2` experiments; no general theorem here. |
| `A = 14` fourth-loss results | Fixed-`k` partial | Outside simplified scope. |
| Rejected impact paper | Rejected | Contains unsupported claims and a wrong legal-move example. |

## 6. What students may say at a fair

A safe formulation, in the students' own words:

> "We study a take-away game with a distance rule that appears in earlier work by Gurvich (2012). We give a new proof of an exact interval formula for the losing-state rows, a rigorous fixed-parameter analysis of a 21-value periodic regime, and a proof of a universal recurrence for the unlimited-move game. We also keep a complete list of what remains open: a parameter-uniform template theorem, endpoint formulas, and uniqueness of the certified ranges."

Do not say:

- "We invented this game."
- "No one has studied this before."
- "We proved the endpoint law / Gold claim / Silver claim."
- "Our computer check proves the formula for all `k`."
- "We proved the template for all `k` in `[1, K_j]`."
- "Our project is guaranteed to advance at DRSEF or TXSEF."

## 7. Search limits and student follow-up

1. The review did not search MathSciNet, zbMATH, every paywalled monograph, or all languages.
2. Not every cited book was read cover to cover.
3. The remaining risk is earlier work on the exact interval formula, the universal recurrence, and the later hierarchy.
4. Each student should independently read:
   - Gurvich 2012, especially Section 9;
   - Whinihan 1963;
   - Schwenk 1970;
   - Golomb 1966;
   - one standard automatic-sequence reference (for example Allouche and Shallit 2003).
5. Record exact page numbers and the ruleset convention from each original source.
6. Write your own citations for the fair; do not copy this file's links without opening them.

## 8. AI-use note

This review is a research aid prepared with AI assistance.
It is not a submission citation list.
The repository's [AI_USE.md](../AI_USE.md) records this use.
Students must verify every source and write their own bibliography and all presented text.
