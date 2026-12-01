# An exact theorem at the first restricted heap

**Status: PROVED from the established universal row theorem.**

## Definitions

In `D(k,1)`, a player removes at most `k` counters. A removal `r` after a removal `s` is legal when `|r-s|>1`. The first move has no previous-removal restriction.

Write `Q_n(k)` for the set of previous removals `s` that make the state `(n,s)` losing. Write `P_0(n;k)` when the unrestricted starting heap `n` is losing.

For the universal game `D(infinity,1)`, let `r(t)=1` if the universal losing-state row at `t` is nonempty. Otherwise set `r(t)=0`.

The source project proves that, for `t>=5`, the universal row is `[t-1,t+1]` if `r(t)=1`, and it is empty if `r(t)=0`.

## Theorem: exact row at `n=k+1`

Let `t>=5`.

**Odd maximum move: `k=2t-1`.** The set of potential P-reaching removals from heap `2t` is

\[
B_{2t}(2t-1)=\begin{cases}\varnothing,&r(t)=0,\\\{t\},&r(t)=1.\end{cases}
\]

Consequently,

\[
Q_{2t}(2t-1)=\begin{cases}[1,2t-1],&r(t)=0,\\[t-1,t+1],&r(t)=1.\end{cases}
\]

The starting heap `2t` is losing if and only if `r(t)=0`.

**Even maximum move: `k=2t`.** The potential P-reaching removals from heap `2t+1` are

\[
B_{2t+1}(2t)=
\left(\{t\}\text{ if }r(t+1)=1\right)
\cup\left(\{t+1\}\text{ if }r(t)=1\right).
\]

The full-state row follows from the interval theorem:

| `(r(t),r(t+1))` | `B_(2t+1)` | `Q_(2t+1)` |
|:--|:--|:--|
| `(0,0)` | empty | `[1,2t]` |
| `(0,1)` | `{t}` | `[t-1,t+1]` |
| `(1,0)` | `{t+1}` | `[t,t+2]` |
| `(1,1)` | `{t,t+1}` | `[t,t+1]` |

The starting heap `2t+1` is losing if and only if both `r(t)` and `r(t+1)` are zero.

## Proof

For any `n<=k`, the finite game and the universal game allow the same removals. Their losing-state rows agree after restriction to the finite set of previous removals. This follows by induction on `n`.

Set `n=k+1`. Removing all `n` counters is not legal, because a player can remove only `k` counters. Consider a permitted removal `a<=k`. The child heap is `v=n-a>=1`.

If `1<=v<=4`, then `a=n-v>=n-4>=6`. The known universal rows `Q_1,Q_2,Q_3,Q_4` contain only previous removals at most three. Thus `a` is not a member of `Q_v`. These moves do not reach losing states.

Now suppose `v>=5`. The universal row theorem states that `a` belongs to `Q_v` exactly when `r(v)=1` and `|a-v|<=1`. Since `v=n-a`, the inequality becomes `|2a-n|<=1`.

When `n=2t`, the only integer candidate is `a=t`. Its child is heap `t`. Thus `B_(2t)` contains `t` exactly when `r(t)=1`.

When `n=2t+1`, the only integer candidates are `a=t` and `a=t+1`. The child of the first is `t+1`. The child of the second is `t`. Their memberships are given by `r(t+1)` and `r(t)` respectively.

A starting heap is losing exactly when no permitted removal reaches a losing child. This gives both starting-position formulas. Apply the already proved interval theorem to obtain the displayed complete rows. This proves the theorem. QED.

## Corollary: fast necessary condition for the three-residue template

Consider the proposed template

\[
\mathcal T(k,A):\qquad P_0(n;k)\iff n\bmod p\in\{0,A,k+A+1\},\quad p=2k+A+2.
\]

Assume `k>=9` and `A>k+1`. The template predicts that `n=k+1` is a winning start. Therefore:

- if `k=2t-1`, then `r(t)=1` is **necessary**;
- if `k=2t`, then `max(r(t),r(t+1))=1` is **necessary**.

A failing condition gives an exact counterexample at `n=k+1`. A passing condition does not prove the template.

The universal sequence is 2-automatic by the earlier project's four-state automaton. Therefore the necessary condition can be checked using a number of state transitions proportional to `log(k)`.

## Relation to the known lower-boundary obstruction

For odd `j>=7`, define

\[
G_{j-2,2}=\frac{2+11\cdot2^{j-2}}{3},\qquad
k_{\min,j}=\frac{11\cdot2^{j-1}-2}{3}.
\]

Exact algebra gives `k_min,j = 2(G_(j-2,2)-1)`. The universal run theorem gives `r(G_(j-2,2)-1)=0` because this index is immediately before a maximal run of ones.

At `k=k_min,j-1`, the heap `n=k_min,j` is the first restricted heap. It is losing by the theorem above. The three-residue template for `A_j=(2+8*2^j)/3` predicts it is winning because `A_j>k_min,j`. Hence the template fails.

This recovers the source project's lower-boundary obstruction with a broader first-heap criterion. It is an alternative derivation of a known result. Do not present it as a new lower-boundary discovery.

## Numerical checks

`test_first_restricted_heap.py` independently compared the predicted complete row with a separate event solver for every `k` from `9` through `3000`.

It also used a direct Boolean solver for `k=9..35`. All comparisons passed.

For `A=21846`, the theorem rules out **8,181** values of `k` in `9..A-2` at the first restricted heap alone. These exclusions are exact consequences of the theorem, not merely scan failures.

## What the theorem does not prove

It does not determine the full sequence of winning starting heaps for a fixed `k`. It does not prove any uniform upper-endpoint formula. It does not show that a template holds when the necessary condition passes.

**Originality status:** not established. This proof is an incremental structural result. Compare it with earlier work before making a novelty claim.
