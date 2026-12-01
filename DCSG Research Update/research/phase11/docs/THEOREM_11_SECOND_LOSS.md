# Phase 11: second losing heap in two infinite parameter families

**Proof status:** Symbolic, conditional on the Phase 10 first-loss theorem and the previously established universal one-run hierarchy. All steps below use exact integers. Finite tests are independent checks, not the basis for the infinite claims.

**Originality status:** Not determined. Do not claim that these theorems are new to the published literature without a complete review.

**Writing style:** ASD-STE100-inspired short sentences. Not officially assessed for ASD-STE100 compliance.

## 1. The game and the target

Fix a positive integer `k`. A player removes `r` counters with `1 <= r <= k`. After the opponent removes `s`, the player must have `|r-s|>1`. A player with no legal move loses. On the first move, there is no previous-removal restriction.

Let `Q_n(k)` be the set of values of the previous removal `s` that make the heap `n` a losing position. If the starting heap `A` is losing, then `Q_A(k)=[1,k]`.

Let `u(v)` be the binary indicator of a nonempty losing-state row in the unrestricted game. An established universal result states that for `v>=5`, if `u(v)=1`, then the unrestricted row is `[v-1,v+1]`. If `v<=k`, the finite row agrees with that unrestricted row after restriction to `[1,k]`.

We want to prove that the **second positive losing starting heap** equals `A+k+1`.

## 2. The bridge lemma: only the midpoint matters

**Lemma 11.1 (second-loss bridge).** Suppose `A>0` is the first positive losing starting heap in `D(k,1)`. Every heap in `[A+1,A+k]` is winning. Put `M=A+k+1`. For each removal `r` with `1<=r<=k`, set `d=k+1-r`. The following statement is exact:

- If `|r-d|>1`, removing `r` from `M` does not reach a losing child state.
- If `|r-d|<=1`, it is enough to find a second removal `q` at heap `A+d` such that `q` reaches a losing child state and `|q-r|>1`.

If that second removal exists for every central pair, then `M` is losing. Therefore, the second positive losing heap is exactly `M`.

**Proof.** From heap `A+h`, `1<=h<=k`, removal `h` leaves heap `A`. This reaches a losing state because `Q_A(k)` is full. Thus all these starting heaps are winning. At heap `M`, removal `r` leaves `A+d`. The next player can remove `d` to reach `A` if `|r-d|>1`. In the remaining cases, the stated move `q` gives that player a legal winning reply. Every possible removal from `M` loses, so `M` is losing. QED.

**Lemma 11.2 (midpoint witness).** Let `n=A+d`. If `v=floor(n/2)` satisfies `v<=k` and `u(v)=1`, set `q=ceil(n/2)`. If `q<=k`, then the removal `q` reaches a losing child state, since `q` belongs to `[v-1,v+1]`. A second option for odd `n` is `q=floor(n/2)` with child `v=ceil(n/2)`, provided that `u(v)=1` and both values are at most `k`.

The candidate first removal is `r=k+1-d`. In all parameter intervals below, the chosen midpoint `q` satisfies `q-r>=2`. It is therefore legal after removal `r`.

A central pair has `|k+1-2d|<=1`. There are at most two such pairs for a fixed `k`. All other first removals are handled by removal `d`.

## 3. Theorem 11.3: two complete infinite families

Let `j>=3` be odd and put `x=2^j`. The following statements hold for **every integer** `k` in the stated interval.

| Family | First positive losing heap A | Proven interval for k | Second positive losing heap |
|---|---|---|---|
| 0 | `(5x+2)/3` | `(4x-2)/3 <= k <= A-1` | `A+k+1` |
| 2 | `(11x+2)/3` | `(10x-2)/3 <= k <= A-1` | `A+k+1` |

Phase 10 proved that `A` is the first positive losing starting heap in these intervals. We prove the new claim by Lemma 11.1.

### 3A. Family 0

Put `A=(5x+2)/3` and `k0=(4x-2)/3`. Here `k0` and `A` are even. For each central pair, `d` is in the range

`(2x-1)/3 <= d <= (5x+2)/6`.

Let `n=A+d`. Choose `q=ceil(n/2)` and `v=floor(n/2)`. The bounds on `d` give

`(7x-2)/6 <= v <= 5x/4`.

The established universal one-run for family 1 at the same `j` is

`c1=(11x+8)/12 <= v < a1=(4x+1)/3`.

Both inequalities follow from

- `(7x-2)/6 - c1 = (x-4)/4 >= 0`;
- `(a1-1) - 5x/4 = (x-8)/12 >= 0`.

Thus `u(v)=1`. We must also check that `q` is legal. Since `d<=floor(k/2)+1`, we have `2n<=2A+k+2`. At `k=k0`,

`3k0-2A-2=(2x-16)/3 >= 0`.

For larger `k`, the inequality remains true. Therefore `n<=2k` and `q<=k`. Also `v<=k`.

For all central pairs, an integer lower bound gives

`q-r >= (A-8)/4 >= 3/2`.

Because `q-r` is an integer, `q-r>=2`. The midpoint move `q` is a legal winning reply. Lemma 11.1 proves that `A+k+1` is the second losing heap. QED.

### 3B. Family 2

Put `A=(11x+2)/3` and `k0=(10x-2)/3`. Both are even. The central values satisfy

`(5x-1)/3 <= d <= (11x+2)/6`.

The smallest `d` occurs only at `k=k0`. At this value,

`n=A+d=(16x+1)/3`

is odd. Choose `q=floor(n/2)=(8x-1)/3`. The remaining heap is

`v=ceil(n/2)=(8x+2)/3`.

This `v` is the start of the established family-0 universal one-run at group `j+2`. Hence `u(v)=1`.

For every other central pair, choose `q=ceil(n/2)` and `v=floor(n/2)`. In this case,

`(8x+2)/3 <= v <= 11x/4`.

The family-0 run at group `j+2` ends immediately before `a_next=(10x+1)/3`. We have

`(a_next-1)-11x/4=(7x-8)/12 >= 0`.

Thus `u(v)=1` for these pairs too.

For every pair, `q<=11x/4+1`. At the smallest allowed `k`,

`k0-(11x/4+1)=(7x-20)/12 >= 0`.

So `q<=k` and `v<=k`. The same integer bound on `q-r` applies. Now `A>=30`, so `q-r>=2`. Lemma 11.1 proves the second-loss formula. QED.

## 4. Theorem 11.4: a partial third family

For each odd `j>=5`, put `x=2^j` and `A=(8x+2)/3`. If

`(11x-4)/6 <= k <= 2x-3`,

then the first two positive losing starting heaps are `A` and `A+k+1`.

**Proof.** Phase 10 gives the first losing heap `A` for these parameters. For a central pair, let `n=A+d`, `q=ceil(n/2)`, and `v=floor(n/2)`. The possible child heaps satisfy

`(43x-8)/24 <= v <= (11x-4)/6`.

The universal one-run for family 2 at the same group is

`c2=(5x+2)/3 <= v < a2=(11x+2)/6`.

The lower gap is `(x-8)/8 >= 0`, and the upper endpoint is exactly `a2-1`. Thus `u(v)=1`.

The inequality `3k0-2A-2=(x-32)/6 >=0`, where `k0=(11x-4)/6`, proves `n<=2k`. Hence `q<=k`. Again `q-r>=2`. Use Lemma 11.1. QED.

**Important limit.** This is a sufficient interval, not the complete second-loss range for family 1. For example, `A=86,k=80` has a first positive losing heap at `86`, but heap `167=A+k+1` is **winning**. A stronger theorem for this family needs a different witness.

## 5. A small example: A=14

Set `j=3`, so `x=8`. Family 0 gives `A=14` and `10<=k<=13`. The two positive losing heaps are `14` and `15+k`.

The critical first removals and winning replies are:

| k | Candidate first removal r | Opponent's winning reply q | Child heap after reply |
|---:|---:|---:|---:|
| 10 | 6 | 10 | 9 |
| 10 | 5 | 10 | 10 |
| 11 | 6 | 10 | 10 |
| 12 | 7 | 10 | 10 |
| 12 | 6 | 11 | 10 |
| 13 | 7 | 11 | 10 |

For `k>=10`, the rows at heaps 9 and 10 give the needed losing child states. In particular, `Q_10(k)=[9,min(11,k)]`. The replies are legal because their sizes differ from the first removal by at least 2.

**A team exercise:** Start from `Q_0=[1,k]`. Use the row recurrence to compute the rows through heap 10. Check the six moves in the table by hand.

## 6. The next small group: A=22

For every `15<=k<=21`, Phase 10 gives first positive losing heap `22`. The complete **finite computational classification** of the second losing heap is:

| k | Second positive losing heap | Equals A+k+1? |
|---:|---:|---|
| 15 | 38 | Yes |
| 16 | 40 | No |
| 17 | 40 | Yes |
| 18 | 64 | No |
| 19 | 66 | No |
| 20 | 52 | No |
| 21 | 52 | No |

These seven entries are independently reproduced by the direct set-based and event-based solvers. The full seven-value table is a finite certificate, not a uniform theorem for higher groups.

**A short symbolic proof for `k=15` and `k=17`.** Phase 10 proves that `A=22` is the first losing heap. For each `15<=k<=17`, the only removal from heap 20 that reaches a losing child is 10. To see this, first consider a child heap `v=20-r<=k`. For `v>=5`, the universal row rule permits only `|2r-20|<=1`. This forces `r=10`, and `u(10)=1`. For `v<=4`, any removal `r=20-v>=16` is too large for the small universal row. If `v>k`, then `r<=20-k-1<=4`; the lower-row estimate from the Phase 10 first-loss proof excludes such small moves. Thus `B_20={10}` and `Q_20=[9,11]`.

At `k=15`, the only central pair has `d=r=8`, and the next player has heap `22+8=30`. The reply `q=10` leaves heap 20, where `10` is in `Q_20`. Because `|10-8|=2`, this reply is legal. Thus the second losing heap is 38.

At `k=17`, the only central pair has `d=r=9`, and the next player has heap 31. The reply `q=11` leaves heap 20, and `11` is in `Q_20`. Because `|11-9|=2`, the second losing heap is 40. Both conclusions are symbolic, conditional on the Phase 10 row estimate.

For `k=16`, the same reply idea does not work: after first removal 9 at heap 39, removing 10 would violate the distance rule. The direct recurrence confirms that heap 39 is winning and the second loss occurs at 40. The precise checks are in `reports/verification.json`.

## 7. What this theorem does NOT prove

The second positive losing heap is only one more starting position. It does not establish the third losing heap, the repeated-state period, or the entire three-residue template. It also does not prove the conjectured upper endpoint for family 1.

**Next proof target:** Find a symbolic theorem for the *third* positive losing heap in family 0. First study the row transitions between `A+k+1` and the next expected loss. Keep the same test-and-proof method. In parallel, find a new witness that extends Theorem 11.4 beyond its short interval in family 1.

## 8. A proved lower bound for the third loss

**Lemma 11.5 (spacing).** In any fixed-`k` version of the game, two consecutive positive losing starting heaps differ by at least `k+1`.

**Proof.** If heap `P` is losing, its full row is `[1,k]`. For each `1<=h<=k`, a player starting with heap `P+h` can remove `h` counters and leave the losing state `P`. Thus heaps `P+1,...,P+k` are winning. QED.

Theorem 11.3 therefore proves a lower bound for the third positive losing heap in families 0 and 2:

`third_loss >= A+2k+2`.

**Unproved family-0 conjecture.** For every eligible family-0 parameter, the third positive losing heap may equal `A+2k+2`. Both independent solvers support this in all 232 family-0 parameter cases through `j=9`. This is **finite evidence**, not a symbolic proof.

The corresponding equality is false in family 2. At `A=30,k=26`, the first three positive losing heaps are `30,57,87`. The spacing lower bound is 84, but it is not attained.

A third loss at the expected position still does not imply a period. At `A=14,k=10`, the first four positive losses are `14,25,36,47`. The original three-residue template fails at the fourth one.
