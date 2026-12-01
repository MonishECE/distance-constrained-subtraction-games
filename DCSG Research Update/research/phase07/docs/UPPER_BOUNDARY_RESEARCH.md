# Upper-boundary mechanism: a derivation agenda

## What is actually known from the source

For A=86, the reported valid k range is [58,78], and k=79 fails at n=492=2p for p=246. For A=342,1366,5462,21846, upper failures are reported at n=p+A with k=314,1252,5008,20026, respectively. The proposed general endpoint law in `notes/current_findings.tex` is explicitly conjectural.

## Targeted mathematical program

1. Define `p=2k+A+2` and `N=p+A`. At the first failing k of the second-position group j>=7, the source reports a newly available move r=A/2 from the unrestricted start N to a losing full-state position `(N-r,r)`.
2. For the putative uniform endpoint, study whether `r=A/2` belongs to `Q_(p+A/2)(k,1)`. This is a Boolean membership question; to turn it into a proof, the team must derive interval endpoints for that entire parameter class, not interpolate from finite data.
3. If `Q_(p+A/2)=[L(k),U(k)]` on a specified segment, the membership condition is `L(k) <= A/2 <= U(k)`. Identify all k where this changes. Carefully justify that the segment formula remains valid up to the threshold.
4. Show the other candidate removals cannot spoil the proposed template before the threshold. An observed transition for one r does not by itself prove the theorem.
5. Prove the row-window equality for a whole interval of k by symbolic induction. A sampled certificate is not enough.

## Candidate alternative: transfer matrix / finite automaton

Represent `Q_n` by `(kind,lo,hi)` and track the previous k rows as the deterministic automaton state. Look for a **parameterized finite partition** of the n-axis into affine regions and an invariant under the recurrence. A machine-suggested partition must be checked algebraically for all k in its claimed range.

## Result labels

- Adjacent failure k=79 at n=492: independently reproduced by exact DP.
- Upper failures for j>=7: stated by source and currently independently checked for selected endpoints only, not all adjacent failures.
- Claimed general K_j: **OPEN**.
- 'This endpoint is globally unique among all k': **OPEN**, not implied by adjoining failures.
