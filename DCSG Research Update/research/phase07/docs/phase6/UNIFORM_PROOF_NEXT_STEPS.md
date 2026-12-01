# Open theorem: a precise next proof target

**Status: unproved.** The work below is a plan for students to investigate. It is not a theorem.

The certified intervals suggest two distinct parts: a short lower boundary layer and a long stable interior.

## A. Prove a seven-parameter boundary rule

For each odd group `j>=5`, there are two candidate parameter intervals. Write their lower endpoints as `a_0(j)` and `a_1(j)`. The completed finite certificates for `j=5,7,9,11,13` have exactly seven nonzero starting-window offsets in each interval:

`k = a_e(j), ..., a_e(j)+6`.

All larger certified `k` values have an exact `t=0` witness. Investigate whether a symbolic proof can show this for every odd `j>=9` (with separately checked exceptions for `j=5,7`). The finite data do not establish the statement for later `j` values.

For the second family, the seven observed offsets obey the exact finite pattern

`[a, a+1, a+1, a+1, a+1, a, a+1]`.

For the first family in `j=9,11,13`, they are

`[2a-3, 2a-1, 2a+1, 2a+1, 2a+2, 2a-1, 2a+2]`.

A proof must derive the rows, not merely these offsets.

## B. Derive uniform interior row formulas

Start from the known universal run formula. Let `p=2k+A+2`. Derive `Q_n(k,1)` for both `0 <= n < k` and `p <= n < p+k`.

The target is the exact equality `Q_i=Q_(p+i)` for every `0<=i<k`. If established symbolically for all `k` in a family, the window-repetition lemma gives a new infinite-parameter theorem.

The main obstacle is that the state row depends on **both** the heap size and the previous removal. Do not replace it with a one-dimensional starting-outcome recurrence.

## C. Establish the upper boundary

For the second family, write the candidate endpoint `K_j` from the residue-dependent formula in `notes/current_findings.tex`. Use the conditional obstruction lemma: if `h=A/2` is in `Q_(p+h)(K_j+1,1)`, then the proposed starting template fails at `n=p+A`.

Prove the required row membership without using a scan or a monotonicity assumption. The sample evidence supports the lemma at `j=7,9,11,13,15,17`, but that sample is not an infinite proof.

## D. Required negative controls

Test the `k=K_j+1` boundary for each claim. Test small odd groups `j=3,5` separately. Check whether a disconnected valid interval appears outside the proposed main interval. Keep every counterexample in the research log.

## E. Fallback if a uniform theorem remains open

Use the certified finite immediate-row-periodicity proposition (10,251 parameters) and the complete universal run proof as rigorously established results. Present the general endpoint equation as a conjecture, with reported endpoint probes clearly separated from full interval certificates.
