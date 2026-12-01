# Theorem C: independent review of the universal run proof

**Scope:** The infinite-removal game `D(infinity,1)`.

**Status:** Mathematical proof review complete for the displayed run formulas, subject to the stated universal recurrence. The recurrence also has an original induction proof in `paper/theorems/theorem_C.tex`. This is a technical review, not a claim of originality.

## Definitions

Set `r(n)=1` when the universal losing-state row is nonempty. The original theorem proves, for `t>=5`,

\[
r(2t)=1-r(t),\qquad
r(2t+1)=1-\max\{r(t),r(t+1)\}.
\]

The direct game recurrence gives the initial states:

`r(0)..r(13) = 11111010111000`.

A *maximal 1-run* is an interval `[a,b]` where every `r(n)` is 1 and the values just outside the interval are 0 (when those values exist). The definition of a maximal 0-run is analogous.

## Lemma 1: doubling a zero-run

If `[u,v]` is a maximal 0-run and `u>=6`, then `[2u,2v]` is a maximal 1-run.

**Proof.** For `u<=t<=v`, the even recurrence gives `r(2t)=1`. For `u<=t<v`, both `r(t)` and `r(t+1)` are zero. Thus `r(2t+1)=1`. Immediately before the interval, `r(u-1)=1` and `r(u)=0`, so `r(2u-1)=0`. Immediately after it, `r(v)=0` and `r(v+1)=1`, so `r(2v+1)=0`. Every recurrence application has `t>=5`. Thus the doubled interval is maximal.

## Lemma 2: no late 1-run is missing

Every maximal 1-run beginning after 10 comes from a maximal 0-run by doubling.

**Proof.** Values 11, 12, and 13 are zero by direct calculation. Take any later index `n` with `r(n)=1`. If `n=2t`, then `r(t)=0`. If `n=2t+1`, then `r(t)=r(t+1)=0`. In both cases `t>=6`. The zero-run that contains `t` doubles by Lemma 1 to a 1-run containing `n`. Two maximal 1-runs cannot overlap. Thus each late maximal 1-run is one doubled zero-run. Its left endpoint is even. No other late 1-runs exist.

## Lemma 3: exact run formulas

For odd `j>=3`, write `x=2^j`. Define

\[
\begin{array}{c|cc}
\varepsilon&G_{j,\varepsilon}&L_{j,\varepsilon}\\\hline
0&(5x+2)/3&(x/2-1)/3\\
1&(8x+2)/3&(2x-1)/3\\
2&(11x+2)/3&(5x-1)/3
\end{array}
\]

The interval of run `epsilon` is `[G, G+L-1]`. The three gaps following these runs have lengths

\[
H_{j,0}=(5x/2+1)/3,\quad
H_{j,1}=(x+1)/3,\quad
H_{j,2}=(4x+1)/3.
\]

The three gaps double into the following runs:

| Gap | New 1-run | Start identity | Length identity |
|---|---|---|---|
| after `(j,0)` | `(j,2)` | `2(G[j,0]+L[j,0])=G[j,2]` | `2H[j,0]-1=L[j,2]` |
| after `(j,1)` | `(j+2,0)` | `2(G[j,1]+L[j,1])=G[j+2,0]` | `2H[j,1]-1=L[j+2,0]` |
| after `(j,2)` | `(j+2,1)` | `2(G[j,2]+L[j,2])=G[j+2,1]` | `2H[j,2]-1=L[j+2,1]` |

Each equation follows by substitution of the formulas above. The test `verify_run_hierarchy_proof.py` checks all six equations as **polynomial identities over rational numbers**. It does not sample only a list of `j` values.

**Base.** The first 1-runs are `[0,4]`, `[6,6]`, and `[8,10]`. Doubling the zero-runs `[7,7]` and `[11,13]` gives `[14,14]` and `[22,26]`. The gap `[15,21]` then doubles to `[30,42]`. These are exactly the group `j=3` formulas.

**Induction.** Assume the group `j` runs and the next groups' order. Their three intervening zero-runs have the listed gap lengths. Lemma 1 and the six exact identities generate run `(j,2)` and the first two runs of group `j+2` with correct endpoints. Lemma 2 shows that the construction misses no other 1-runs. Induction on odd `j` proves the hierarchy. The first three exceptional runs were handled in the base calculation.

## Independent checks performed

- A direct full-state solver computed the first 51 universal rows from the move rules.
- The binary recurrence was then independently evaluated through `n=2,000,000`.
- All 29 maximal 1-runs completed before this horizon matched the closed formulas.
- Six start/length equalities were verified symbolically in `Q[x]`.

The first three items are tests. The lemma proofs and exact identities establish the mathematical claim.

## Additional consequence

An eventually periodic binary sequence has a natural density of 1-values. The separately proved dyadic-block count for this universal sequence gives limiting block densities `1/3` and `2/3` on alternating levels. Therefore the universal sequence is **not eventually periodic**. This does not contradict the fixed-`k` eventual-periodicity theorem, because its finite-memory argument assumes a finite move bound.

**Remaining originality task:** Check whether the exact universal recurrence and the nonperiodicity result already appear in earlier papers. Do not present either as a first discovery without that check.
