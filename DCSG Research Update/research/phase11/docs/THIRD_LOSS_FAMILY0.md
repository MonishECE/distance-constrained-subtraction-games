# Phase 11 extension: third losing heap in the full family-0 interval

**Status: PROVED symbolically, conditional on the established universal run hierarchy and Phase 10 first-loss theorem.** The full-state diagonal lemma is part of the result. Its originality has not been established.

The proof uses short sentences and one step at a time. The style is ASD-STE100-inspired. It is not formally certified.

## 1. Exact theorem

Let `j>=3` be odd. Put `x=2^j`, `A=(5x+2)/3` and `k0=(4x-2)/3`. Fix any integer `k` with `k0<=k<=A-1`.

**Theorem 11.7 (third positive losing heap).** The first three positive losing starting heaps in `D(k,1)` are exactly

`A,  A+k+1,  A+2k+2`.

The first loss follows from Phase 10. The second follows from Theorem 11.3. We now prove the third.

The proof also establishes a full-state row identity:

**Lemma 11.6 (diagonal strip).** For every integer `h` with

`x <= h <= min(k,5x/4+1)`, we have

`Q_(A+h)(k) = [h-1,min(k,h+1)]`.

This is a row identity, not only a starting-position outcome.

## 2. Results imported from earlier proofs

We use only three established facts.

1. Heap `A` is the first positive losing starting heap. It has the full row `Q_A(k)=[1,k]`.
2. Before the first loss, every row with `k<v<A` is either empty or has upper endpoint at most `ceil(v/2)+1`. This follows from the middle-removal argument in Phase 10, Step 4: no small removal to a new child can be a winning move.
3. The universal binary sequence `u(v)` has the following intervals for odd `j>=3`. Put
   `c1=(11x+8)/12`, `a1=(4x+1)/3`. The interval `[c1,a1-1]` is a run of ones. The interval `[a1,A-1]` is a run of zeros. The second interval is the gap between two consecutive maximal one-runs in the proven universal hierarchy.

For a child heap `v<=k` with `v>=5`, the finite losing row is empty when `u(v)=0`. When `u(v)=1`, it is the unrestricted row `[v-1,v+1]` restricted to `[1,k]`.

The exact row rule is: if `B_n={r: 1<=r<=min(k,n), r in Q_(n-r)}` is empty, then `Q_n=[1,k]`. Otherwise

`Q_n=[max(1,max B_n-1),min(k,min B_n+1)]`, with an empty interval if the lower end exceeds the upper end.

## 3. Prove the central band is empty

**Lemma 11.5 (central empty band).** For every `k0<=k<=A-1` and every integer

`x/2 <= t <= 5x/8+1`, the row `Q_(A+t)(k)` is empty.

**Proof.** Set `n=A+t`. Removal `t` reaches heap `A`, so `t` is in `B_n`.

Choose the second removal `q=ceil(n/2)`. Its child heap is `v=floor(n/2)`. We prove that this child state is losing.

At the smallest `t`, the lower estimate is

`v >= (13x-2)/12 >= c1`, because the second difference is `(x-5)/6 >= 0`.

At the largest `t`, we have

`n <= A+5x/8+1 = (55x+40)/24`.

The comparison with the smallest move limit is

`2k0 - (55x+40)/24 = 3(x-8)/8 >=0`.

Thus `n<=2k0`. It follows that `q<=k0<=k` and `v<=k0=a1-1`. Therefore `v` lies in the universal one-run `[c1,a1-1]`. The midpoint reply `q` reaches a losing child state.

Finally,

`q-t >= (A-t)/2 >= (25x-8)/48 >= 4`.

The two winning removals `t` and `q` differ by at least 4. No preceding removal can be within one of both moves. Hence the row at `A+t` is empty. QED.

## 4. Prove the diagonal strip

**Proof of Lemma 11.6.** Fix `x<=h<=min(k,5x/4+1)`. Set `n=A+h`. Removal `h` reaches losing heap `A`. Hence `h` belongs to `B_n`.

We prove that no other removal `r` belongs to `B_n`.

**Case 1: `r<h`.** The child heap is `A+t` with `t=h-r>0`. Removal `t` reaches `A`. Thus any losing-state row at heap `A+t` is contained in `[t-1,t+1]`. If `r` belongs to that row, then `|r-t|<=1`. Since `h=r+t`, this gives

`x/2 <= t <= 5x/8+1`.

But Lemma 11.5 says the row `Q_(A+t)` is empty. This is impossible.

**Case 2: `r>h`.** Put `v=n-r`. Then `h+1<=v<A`.

If `v<=k`, the finite row equals the unrestricted row. Membership of `r` would require `u(v)=1` and `|r-v|<=1`. Since `n=r+v`, we would have

`ceil((n-1)/2) <= v <= floor((n+1)/2)`.

The lower bound `n>=A+x=2a1` gives `v>=a1`. The upper bound

`n <= A+5x/4+1 <= 2A-3`

gives `v<=A-1`. The second inequality holds because its difference is `(5x-40)/12 >=0`. Therefore `v` lies in the known universal zero-run `[a1,A-1]`. This contradicts `u(v)=1`.

If `v>k`, we have `k<v<A`. The Phase 10 pre-first-loss row bound gives

`r <= ceil(v/2)+1 <= A/2+1 <= x`.

The last inequality holds because `x-(A/2+1)=(x-8)/6 >=0`. But `r>h>=x`. This is impossible.

Both cases exclude every `r` other than `h`. Thus `B_n={h}`. The exact row rule gives

`Q_(A+h)=[h-1,min(k,h+1)]`.

This proves the diagonal strip. QED.

## 5. Prove the third losing heap

**Proof of Theorem 11.7.** Put `B=A+k+1`. Theorem 11.3 proves that `B` is the second positive losing heap. Since it is losing, the next `k` heaps are winning. Thus the next possible losing heap is

`C=B+k+1=A+2k+2`.

Consider an arbitrary first removal `r` from heap `C`. Set `d=k+1-r`. If `|r-d|>1`, the next player can remove `d` and leave losing heap `B`.

Now suppose `|r-d|<=1`. Define

`m=k+1+d`, `q=ceil(m/2)`, and `h=floor(m/2)`.

The remaining heap after the first removal is `B+d=A+m`. If the next player removes `q`, the heap becomes `A+h`.

The central-pair bounds give

`2x <= m <= (5x+2)/2`.

Hence `x<=h<=5x/4`. Also `m<=2k` for `k>=10`, so `q<=k`, and `h<=k`.

Because `q` is `h` or `h+1`, Lemma 11.6 shows that `q` belongs to `Q_(A+h)`.

The distance condition is also satisfied:

`q-r >= (3d-k-1)/2 >= (k-5)/4 >= 5/4`.

Since `q-r` is an integer, `q-r>=2`. Thus `q` is a legal winning reply after removal `r`.

Every first removal at heap `C` has a winning reply. Therefore `C` is losing. No heap between `B` and `C` is losing. Hence `C` is the third positive losing starting heap. QED.

## 6. Student examples

- `j=3`: `A=14`, `10<=k<=13`. For `k=11`, the first three losses are `14,26,38`.
- `j=5`: `A=54`, `42<=k<=53`. For `k=42`, the first three losses are `54,97,140`.
- `j=7`: `A=214`, `170<=k<=213`. For `k=170`, the first three losses are `214,385,556`.

The third-loss reply at `j=3,k=11` is easy to check. At heap `38`, the only central first removal is `r=6`. The remaining heap is `32`. The next player removes `q=9` and leaves heap `23=A+9`. The diagonal row is `Q_23=[8,10]`. Thus the next player wins.

## 7. Scope and next work

This theorem fixes only the first three positive losing heaps. It does **not** establish a period or the full three-residue formula. The first three losses do not determine the fourth in general.

**Next target:** Prove the fourth loss or derive an invariant for entire repeated-state windows. For family 0, investigate whether the diagonal-row strip can be transported forward after the second and third losing heaps. A complete uniform period proof requires the recurrence to close across a full finite-memory block.

**Negative controls:** The family-2 formula `third=A+2k+2` fails at `A=30,k=26`: the first three losses are `30,57,87`, not `30,57,84`. At `A=14,k=10`, the first four losses are `14,25,36,47`, so the first three values alone do not prove the original three-residue periodic template.

**Verification:** Run `python tests/test_third_family0.py`. The tests check complete finite windows, empty rows, diagonal rows, and winning replies. The symbolic proof, not the finite tests, supports the theorem for all eligible parameters. This technical supplement does not establish priority over prior research.
