# Updated research checklist after Phase 11

| Result | Status | Scope |
|---|---|---|
| Phase 10 first-loss theorem | PROVED, imported result | Three infinite first-loss parameter families |
| Lemma 11.1 second-loss bridge | PROVED | Every k and every first losing heap A |
| Lemma 11.2 midpoint winning reply | PROVED | Exact sufficient condition based on universal rows |
| Family-0 second positive losing heap | PROVED | All odd j>=3; every k in first-loss interval |
| Family-2 second positive losing heap | PROVED | All odd j>=3; every k in first-loss interval |
| Family-1 lower subinterval | PROVED | All odd j>=5; (11*2^j-4)/6 <= k <= 2^(j+1)-3 |
| A=22 special second-loss results k=15 and 17 | PROVED from prior row estimate | Independent small symbolic replies via Q20 |
| Small A=22 complete second-loss classification | FINITE COMPUTER-ASSISTED CHECK | k=15..21; two independent algorithms |
| Cross-solver and midpoint tests | TESTED | Exact coverage in verification.json |
| Universal spacing lower bound between losing heaps | PROVED | Consecutive positive losing starting heaps differ by at least k+1 |
| Family-0 central band of empty rows | PROVED | Every odd j>=3 and every k in the full first-loss interval |
| Family-0 diagonal full-state row strip | PROVED | x<=h<=min(k,5x/4+1) |
| Family-0 third loss equals A+2k+2 | PROVED | Uniform symbolic theorem for all odd j>=3 |
| Third positive losing heap for other infinite families | OPEN | Family 2 has a counterexample to equality with spacing bound |
| Fourth positive losing heap in family 0 | OPEN | Next theorem target |
| Family-1 second-loss formula across all certified regimes | OPEN | Current midpoint method not sufficient |
| Complete periodic three-residue template | OPEN | Needs more than two losing heaps |
| General upper-endpoint K_j theorem | OPEN | Symbolic proof not established |
| Comprehensive originality review | OPEN | Prior-art proof-by-proof comparison needed |
| Original GitHub integrated verification | BLOCKED | Repo branch permission; main unchanged |

## Use this package

Apply it as a supplement, not as a replacement of the original GitHub repo. Keep all negative controls. Do not add new claims to an ISEF poster until the team checks the underlying mathematics.

The next exact research task is to classify the **fourth** losing heap in the smallest family-0 interval k=10..13 and then establish the relevant row formulas. The naive formula `A+3k+3` is not valid for every k (counterexample k=11).
