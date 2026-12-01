# A uniform zero-run obstruction for distance-constrained subtraction games

**Status:** Symbolic theorem proved from the Phase 8 first-restricted-heap theorem and the universal recurrence. Numerical tests provide separate checks. **Originality has not been established.**

## Define the game

Fix `m=1` and a maximum move `k`. A player removes an integer `r` between 1 and `min(k,n)`. After a previous removal `s`, the player must satisfy `|r-s|>1`. The first move is unrestricted by `s`. A player with no legal move loses.

Let `r(t)` be the universal game's indicator of a nonempty losing-state row. Let `P0(n;k)` mean that the initial heap `n` is losing in the finite game `D(k,1)`.

## Theorem 1 — Exact zero-run obstruction

Let `5<=a<=b` and suppose

`r(a)=r(a+1)=...=r(b)=0`.

Then every integer `k` in the inclusive range

`2a-1 <= k <= 2b-1`

satisfies `P0(k+1;k)`. For `k>=9`, the converse holds: if `P0(k+1;k)`, then `k` lies in an interval of this form for a maximal zero-run `[a,b]` of the universal sequence.

### Proof

If `k` is odd, write `k=2t-1`. The Phase 8 theorem gives `P0(k+1;k)` if and only if `r(t)=0`. Thus every odd `k` from `2a-1` through `2b-1` has the property.

If `k` is even, write `k=2t`. The Phase 8 theorem gives `P0(k+1;k)` if and only if `r(t)=r(t+1)=0`. Thus every even `k` from `2a` through `2b-2` has the property.

These odd and even integers form exactly the complete interval `[2a-1,2b-1]`. Conversely, either condition identifies one zero or two adjacent zeros inside a maximal zero-run. This proves the claim. QED.

## Corollary 2 — Exclude candidate three-residue templates

For positive `A`, set `p=2k+A+2`. The proposed template is

`P0(n;k) iff n mod p is in {0,A,k+A+1}`.

Assume `k>=9` and `A>k+1`. The template predicts that the heap `n=k+1` is winning. If `k` is in a zero-run obstruction interval, Theorem 1 says that `n=k+1` is losing. Therefore the template fails **at this exact heap**.

For fixed `A`, intersect each obstruction interval `[2a-1,2b-1]` with `[9,A-2]`. Every integer in the intersection is excluded. The theorem does not say that all parameters outside these intervals are valid.

## Theorem 3 — Exact binary-state counting algorithm

The universal recurrence holds for all `t>=5`:

`r(2t)=1-r(t)`

`r(2t+1)=1-max(r(t),r(t+1))`.

Set `V(t)=(r(t),r(t+1))`. A binary transition on `V(t)=(a,b)` is

* digit 0: `V(2t)=(1-a,1-max(a,b))`;
* digit 1: `V(2t+1)=(1-max(a,b),1-b)`.

Every integer `t>=5` has one unique ancestor in `{5,6,7,8,9}` under repeated division by 2 until the result is below 10. These five root binary strings form a prefix-free collection: `101`, `110`, `111`, `1000`, `1001`.

For `k=2t-1`, the obstruction holds when the first component of `V(t)` is zero. For `k=2t`, it holds when both components are zero.

An exact digit dynamic program counts these two classes for `t` below the corresponding limits. It uses four automaton states and five root prefixes. The supplied implementation uses `O((log A)^2)` operations and `O(log A)` auxiliary space for its binary limits and recursion cache. It does not compute finite-game rows for every candidate parameter.

### Verified calculations

| Parameter A | Count of rejected k in [9,A-2] |
|---:|---:|
| 21846 | 8181 |
| 89478486 | 33554415 |

Independent checks: recurrence transitions for `t=5..99999`; exact counts against direct enumeration for `A=11..600`; full direct enumeration for `A=21846`; the Phase 8 finite-state checks for the first restricted heap.

**Limits:** These counts concern only the first-restricted-heap obstruction. Other move limits can fail the template at later heap sizes. This calculation cannot prove the candidate upper-endpoint law or complete interval validity.

## How to reproduce

```bash
python tests/test_zero_run_obstruction.py
```

No external Python packages are required. Keep this theorem separate from the original Theorem C until its mathematical proof and novelty have been reviewed by the student authors.

## Theorem 4 — Closed-form exclusion count for every odd group

For every odd integer `j>=3`, define

\[
A_j=\frac{2+8\cdot2^j}{3},\qquad T_j=A_j/2-1.
\]

The number `F_j` of integers `k` in `[9,A_j-2]` for which the first restricted heap `k+1` is losing is **exactly**

\[
\boxed{F_j=2^j-\frac{j+9}{2}.}
\]

This counts necessary obstructions to the three-residue template. It does not count every parameter where the template fails.

### Symbolic proof

The universal run hierarchy gives the first three maximal runs of ones as `[0,4]`, `[6,6]`, and `[8,10]`. Thus the zero-runs with endpoints at most `T_3=10` are `[5,5]` and `[7,7]`. Each zero-run of length one excludes one value of `k`. Therefore `F_3=2`.

For odd `j>=5`, the formula for the third run of ones in group `j-2` shows that its right endpoint is

\[
G_{j-2,2}+L_{j-2,2}-1=\frac{4\cdot 2^j-2}{3}=T_j.
\]

Hence `T_j` is always the end of a maximal run of ones. No zero-run is cut in half at the cutoff `T_j`.

Pass from group `j` to group `j+2`. The universal run hierarchy adds exactly three complete zero-runs between `T_j` and `T_(j+2)`. Their lengths are

\[
\ell_1=\frac{2^j+1}{3},\qquad
\ell_2=\frac{5\cdot2^{j-1}+1}{3},\qquad
\ell_3=\frac{2^j+1}{3}.
\]

For any complete zero-run of length `L`, Theorem 1 excludes exactly `2L-1` integers `k`. Thus

\[
\begin{aligned}
F_{j+2}-F_j
&=(2\ell_1-1)+(2\ell_2-1)+(2\ell_3-1)\\
&=2\bigl(\ell_1+\ell_2+\ell_3\bigr)-3\\
&=3\cdot2^j-1.
\end{aligned}
\]

Starting with `F_3=2`, induction on odd `j` gives

\[
F_j=2^j-\frac{j+9}{2}.
\]

This is a symbolic proof for every odd `j>=3`, not a fit to the finite test values. The proof relies on the previously proved infinite universal run hierarchy.

### Independent checks

The four-state binary counter matched this formula for 50 odd groups from `j=3` through `j=101`. For small `A`, the counter also matched direct enumeration. These tests are separate from the proof.

### Interpretation

Since `A_j=(2+8\cdot2^j)/3`, the fraction excluded by the first-heap test tends to `3/8` along these group values:

\[
\lim_{\substack{j\to\infty\\j\text{ odd}}}\frac{F_j}{A_j-10}=\frac{3}{8}.
\]

This limit is about the **fraction of move limits excluded by the first-restricted-heap test**, not the density of losing positions in a game. It does not contradict the result that the universal sequence has no natural density.
