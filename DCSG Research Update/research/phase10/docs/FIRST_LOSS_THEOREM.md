# Phase 10: a uniform theorem for the first losing heap

**Writing:** Short sentences. Define each symbol. Use consistent terms. This document follows an ASD-STE100-inspired style. It has not had an official STE compliance review.

**Proof status:** The symbolic arguments below are complete, conditional on the universal row theorem and the universal run hierarchy established earlier in the project. A separate test program checks examples. No test replaces a proof.

**Originality status:** Open. Do not describe this result as a first discovery before a full literature comparison.

## 1. Define the game

Fix the maximum removal `k` and set `m=1`. A player removes an integer `r` with `1<=r<=min(k,n)`. After the opponent removes `s`, the player must also satisfy `|r-s|>1`. The first move has no restriction from a previous move. The player with no legal move loses.

- `Q_n(k)` is the set of previous removal values `s` in `{1,...,k}` for which the state with `n` counters is losing.
- `B_n(k)={r:1<=r<=min(k,n), r in Q_(n-r)(k)}` is the set of moves that can reach a losing child state.
- `P0(n;k)` says that a player loses when starting with `n` counters and no previous removal.
- `u(v)` is the binary indicator that the *unrestricted* (`k=infinity`) losing-state row at `v` is nonempty. It is `1` for nonempty and `0` for empty.

The exact row identity from the project is:

- If `B_n` is empty, `P0(n;k)` holds and `Q_n(k)=[1,k]`.
- If `B_n` is nonempty, `Q_n(k)=[max(1,max(B_n)-1),min(k,min(B_n)+1)]`, or empty if the lower end exceeds the upper end.

For `v>=5`, the universal row is either `empty` or `[v-1,v+1]`. It is the latter exactly when `u(v)=1`. For `v<=4`, the universal row lies in `[1,v+1]`. The finite and unrestricted rows agree for heap sizes `v<=k`, after restricting previous-removal values to `1..k`.

## 2. The main theorem: exact first positive losing heap

**Theorem 10.1 (Uniform first-loss theorem).** Let `6<=c<a`. Assume:

1. `u(v)=1` for every `c<=v<a`;
2. `u(a)=0`;
3. `a<=k<2a` and `k>=2c-2`;
4. `k+floor((k+1)/2)>2a`.

Then every initial heap `n` with `1<=n<2a` is winning, and the initial heap `n=2a` is losing:

`not P0(n;k)` for `1<=n<2a`, and `P0(2a;k)`.

### Proof, step by step

**Step 1.** Every heap `1<=n<=k` is winning. The player can remove all `n` counters. The next player has no counters and loses.

**Step 2.** Consider `k<n<2a`. Separate a candidate removal `r` into two groups.

*Old child:* `v=n-r<=k`. Then `Q_v(k)` agrees with the appropriate universal row. For `v>=5`, `r` can belong to this row only if `u(v)=1` and `|r-v|<=1`. Thus `|2r-n|<=1`. These are called the *middle removals*. If `v<=4`, the universal row contains only previous removals `<=v+1`. But `r=n-v>=k+1-v>=7`. Thus no move to such a child is in `B_n`.

*New child:* `v=n-r>k`. Then `r<=n-k-1<=2a-k-1`. These are called the *small removals*. We will show that none reaches a losing state.

**Step 3.** A middle removal exists for each `k<n<2a`.

- If `n=2x`, then `c<=x<=a-1`. Removal `r=x` has child `x`, and `u(x)=1`. Thus `r=x` belongs to `B_n`.
- If `n=2x+1`, then `c-1<=x<=a-1`. If `x=c-1`, use `r=x`, which has child `c` and satisfies `u(c)=1`. Otherwise use `r=x+1`, which has child `x` and satisfies `u(x)=1`.

All these middle removals and their children are at most `a`, so they are allowed because `k>=a`.

**Step 4.** Prove by induction on `n` that every row `Q_n(k)` with `k<n<2a` has lower endpoint at least `floor(n/2)-1`.

Let `T=floor((k+1)/2)-1`. The numeric condition in the theorem gives

`2a-k-1 < T`.

If a candidate removal `r` reaches a new child `v>k`, then `r<=2a-k-1<T`. By induction, any previous row `Q_v(k)` for `k<v<n` has lower endpoint at least `floor(v/2)-1>=T`. Hence `r` cannot belong to `Q_v(k)`. For the first new row, no such child exists and the argument starts without an assumption.

Thus `B_n` contains only the middle removals from Step 3. These removals are nonempty and are either one midpoint or two consecutive midpoints. The row identity gives a nonempty `Q_n(k)` with lower endpoint at least `floor(n/2)-1`. This finishes the induction. Because `B_n` is nonempty, the starting heap `n` is winning.

**Step 5.** Set `n=2a`. If a removal reaches an old child with size at least 5, it can be in `B_(2a)` only when it removes `a` counters and `u(a)=1`. But `u(a)=0`. For an old child of size `v<=4`, the removal is `2a-v>=10` because `a>=7`, while the small universal row contains only previous removals at most `v+1<=5`; hence this move is also excluded. Every removal that reaches a new child is smaller than `T`, so the bound from Step 4 excludes it too. Thus `B_(2a)` is empty. The starting heap `2a` is losing. **QED.**

### Important scope

This theorem describes the **first positive losing starting heap only**. It does not give the later pattern of losing starting heaps. It does not establish any proposed period.

## 3. A simpler parameter interval

Suppose the run of ones is maximal: `u(c-1)=0`, `u(c)=...=u(a-1)=1`, and `u(a)=0`. Put `L=a-c`.

**Corollary 10.2.** If `c>=2L+4`, then for **every** integer

`2c-2 <= k <= 2a-1`,

the first positive losing starting heap is exactly `2a`.

**Proof.** At the lower endpoint `k=2c-2`, we have `k>=a` and

`k+floor((k+1)/2)=(2c-2)+(c-1)=3c-3>2c+2L=2a`.

The left side increases with `k`, so Theorem 10.1 applies to the entire interval. **QED.**

**Corollary 10.3 (Sharp adjacent failure).** Under the assumptions of Corollary 10.2, at `k=2c-3` the starting heap `2a` is winning.

**Proof.** The initial heap `2c-2=k+1` is losing by the Phase 8 first-restricted-heap theorem, because `u(c-1)=0` and `k=2(c-1)-1`. Thus its full losing-state row is `[1,k]`. From heap `2a`, remove `2L+2` counters. The remaining heap is `2a-(2L+2)=2c-2`. This removal is legal because `2L+2<=2c-3` follows from `c>=2L+4`. It reaches a losing child state. Hence heap `2a` is winning. **QED.**

**Warning:** This sharp adjacent statement does not prove that all smaller `k` are excluded. There may be disconnected valid intervals. It also does not establish the whole starting-position template.

## 4. Infinite families from the universal run hierarchy

For every **odd** `j>=3`, put `x=2^j`. Earlier work proves the following three maximal runs of ones and their lengths. A zero follows each run. Set `A=2a`. The table gives the complete parameter intervals in which **A is the first positive losing starting heap**.

| Family | First losing heap `A` | Lower parameter `k_min` | Upper parameter | Valid j |
|---|---|---|---|---|
| 0 | `(5x+2)/3` | `(4x-2)/3` | `A-1` | odd `j>=3` |
| 1 | `(8x+2)/3` | `(11x-4)/6` | `A-1` | odd `j>=5` |
| 2 | `(11x+2)/3` | `(10x-2)/3` | `A-1` | odd `j>=3` |

**Exceptional small group:** For family 1 at `j=3`, the theorem gives `A=22` and the interval `15<=k<=21`. The lower endpoint `14` does not satisfy the uniform inequality. It also has `A=22` as a winning heap. At `k=14`, removal `7` leaves heap `15`. The full losing-state row at heap 15 is `[6,8]`, so removal 7 reaches a losing state.

### Algebra for the three families

These formulas use only substitutions in the established universal run hierarchy.

- **Family 0:** `c=(2+2x)/3`, `a=A/2`, `L=(x-2)/6`. The inequality `c>=2L+4` becomes `x>=8`. This holds for every odd `j>=3`.
- **Family 1:** `c=(8+11x)/12`, `a=A/2`, `L=(5x-4)/12`. The inequality becomes `x>=32`. This holds for every odd `j>=5`. Use the exceptional calculation for `j=3`.
- **Family 2:** `c=(5x+2)/3`, `a=A/2`, `L=(x-2)/6`. The inequality holds for every odd `j>=3`.

Each lower endpoint is `k_min=2c-2` in the main table. Corollary 10.3 proves the immediately preceding `k` has a winning heap at `A`.

This proves a **uniform positive statement for infinitely many parameters**. It is weaker than a uniform periodicity theorem.

## 5. Examples that students can check

### Example A: `A=54`

The universal sequence is 1 on `[22,26]` and 0 at 27. Thus `c=22`, `a=27`, and `L=5`. Since `22>=2*5+4`, every `k` from 42 through 53 has its first positive losing initial heap at 54. At `k=41`, removal 12 from 54 leaves heap 42, which is a losing state for every previous removal. Thus heap 54 is winning at `k=41`.

### Example B: `A=86`

The universal sequence is 1 on `[30,42]` and 0 at 43. Thus `c=30`, `a=43`, and `L=13`. Every `58<=k<=85` has first positive losing heap 86. At `k=57`, removal 28 from heap 86 reaches the losing state at heap 58, so 86 is winning.

**Do not confuse the results:** The earlier three-residue periodic template is certified for `58<=k<=78`. At `k=79`, heap 86 is still the first losing heap, but the proposed full template fails at `n=492`: the template predicts losing, and the exact solver finds winning.

### Example C: `j=25`, family 1

Put `x=2^25`. The theorem proves that **every** integer

`61,516,458 <= k <= 89,478,485`

has its first positive losing initial heap at

`A=89,478,486`.

This is `27,962,028` parameter values. The conclusion is symbolic. It does not require 27 million separate game computations. Only the much narrower previously verified endpoint claims concern the full periodic template.

## 6. Verification and research status

- A direct set-based solver and an event-based interval solver were compared independently for small parameters.
- All first-loss conditions were tested for entire short intervals, including the preceding lower parameter.
- The universal recurrence was checked against a direct solver.
- Group formulas were checked with exact integer arithmetic for 100 odd indices `j=3,...,201` and all three families.
- Selected parameters in every group from `j=3` through `j=17` were tested directly without reading earlier certificate tables.

Read `reports/phase10_verification.json` for exact counts and examples. A second test gives exact rows and outcomes at `k+2,...,k+5`; read `docs/EARLY_HEAP_STRIP.md`.

**Still open:** Prove the whole repeated-state window and three-residue template for all `k` in a family; prove the upper endpoints; complete the literature novelty review; integrate the new theorem into the original GitHub repository on a branch with permission.
