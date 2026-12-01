# Phase 11 research log

Date: 2026-11-22. Use the live conversation record as the source for this phase; earlier phase labels are retained for compatibility.

## Cycle 1: Start with A=14

Hypothesis: If 14 is the first positive losing heap for k=10..13, then the second is 14+k+1.

Method: Derive the second-loss bridge and enumerate only the central first removals. A row at heap 9 or 10 supplies a second legal reply.

Outcome: Symbolic proof obtained for all four values of k. Both exact solvers agree.

## Cycle 2: Try a uniform result

Hypothesis: Midpoint replies from a known universal one-run prove the second-loss formula in full first-loss parameter intervals.

Family 0 outcome: PROVED symbolically for every odd j>=3 and every parameter in the Phase 10 family-0 interval. The key midpoint lies inside the family-1 universal one-run at the same j.

Family 2 outcome: PROVED symbolically for every odd j>=3 and every parameter in the Phase 10 family-2 interval. One boundary pair needs the lower midpoint. Other pairs use the upper midpoint. The child lies inside the family-0 universal one-run at j+2.

## Cycle 3: Try the middle family

A single universal one-run does not cover every parameter. At A=22, k=16, the proposed second heap 39 is winning. At A=86, k=80, the proposed second heap 167 is winning. A blanket theorem is false.

Revised hypothesis: Restrict the middle family to `(11x-4)/6 <= k <= 2x-3` for odd j>=5. This keeps the midpoint child in the family-2 universal one-run.

Outcome: PROVED symbolically for the stated shorter interval. Do not extend beyond this interval without another witness.

## Cycle 3b: Complete the smallest middle-family symbolic cases

The prior first-loss proof gives lower-endpoint information for new rows up to heap 21. This establishes `B_20={10}` and `Q_20=[9,11]` for k=15,16,17. The midpoint bridge then gives a complete symbolic second-loss proof for k=15 and k=17. The k=16 candidate fails because the proposed reply differs from the prior removal by only one. The full seven-case A=22 classification remains a finite computer-assisted check.

## Cycle 4: Independent tests

Two distinct implementations, one with explicit state sets and one with interval/event propagation, agree for the specified small parameters. The full theorem families are checked for all k in the tested j<=9 groups. Exact inequality and universal indicator tests extend much further. See `reports/verification.json`.

## Cycle 5: Next open problem

First target: a symbolic third-positive-losing-heap theorem in the simplest family-0 interval. The PROVED spacing lemma gives a lower bound `A+2k+2`. A finite scan for 232 family-0 parameters through `j=9` found equality at that bound. This equality is a CONJECTURE for the infinite family. Do not claim a complete period from three losing heaps.

Second target: find additional winning replies for the middle family beyond `k=2x-3`. A proof must cover rows that are not in the unrestricted middle one-run. No such uniform proof is included in this phase.

## Cycle 6: third-loss conjecture and negative control

A general spacing lemma proves that every two consecutive losing starting heaps are at least `k+1` apart. This gives `third_loss >= A+2k+2` after Theorem 11.3. A solver tested every family-0 parameter for `j=3,5,7,9` (232 pairs). The third loss matched the lower bound in every test. The infinite statement is NOT proved.

The analogous equality fails in family 2. For example, `A=30,k=26`, the first three positive losses are `30,57,87`, while the lower bound is 84. Also, even three matching losses do not establish a repeated period: `A=14,k=10` has losses `14,25,36,47,...`, but the original three-residue template would not include 47.

## Research integrity

No new mathematical result here is claimed to be novel relative to all prior publications. Gurvich's earlier work on repetition restrictions remains important. ISEF materials must be authored by the students under the applicable rules. GitHub `main` remains unchanged.

## Cycle 7: prove the third loss in family 0

A refined witness test showed that a response near `3(k+1)/4` works in every tested central case. The witness can be expressed as `q=ceil((k+1+d)/2)`. The corresponding child heap is `A+h`, where `h=floor((k+1+d)/2)` lies near `3k/4`.

The next proof step was to establish a **diagonal full-state strip**. The preceding universal one-run gives an empty middle band `Q_(A+t)=empty` for `x/2<=t<=5x/8+1`. The following universal zero-run excludes large midpoint removals. The Phase 10 pre-first-loss row bound excludes the remaining small moves. These facts show `B_(A+h)={h}` and thus `Q_(A+h)=[h-1,min(k,h+1)]` for `x<=h<=min(k,5x/4+1)`.

The diagonal strip gives an explicit winning reply to every central first move from `A+2k+2`. The general spacing lemma excludes any intervening losing starting heap. Therefore the first three positive losing starting heaps are exactly `A,A+k+1,A+2k+2` for every odd j>=3 in the full family-0 first-loss parameter interval.

Status: **PROVED symbolically** from the established universal run hierarchy and Phase 10 first-loss proof. Tests checked 237 complete fixed-parameter windows, 13,518 empty-band rows, 26,561 diagonal-strip rows, and 355 central winning replies. Independent explicit-set crosschecks covered 16 small parameters.

The original three-residue period and the fourth positive losing heap remain OPEN. The finite checks confirm the new proof but are not its basis.

## Cycle 8: early fourth-loss evidence (not proved uniformly)

Two exact solvers classify the first four losses for family-0 j=3: k=10 gives 14,25,36,47; k=11 gives 14,26,38,52; k=12 gives 14,27,40,53; and k=13 gives 14,28,42,56. The spacing lemma proves only `fourth >= A+3k+3`. Equality fails already at k=11. This is a useful negative control for the next theorem. The data are in `data/a14_first_four_losses.csv`.
