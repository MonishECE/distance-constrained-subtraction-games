# Open mathematical problems (ranked)

## 1. Uniform upper endpoint theorem — highest priority

For odd j in {5,7,9,11,13}, the second-position universal run starts are
`A_j = (2 + 8*2^j)/3`. Reported valid intervals are

`(11*2^(j-1)-2)/3 <= k <= K_j`

with `K_5=78, K_7=313, K_9=1251, K_11=5007, K_13=20025`.
The deficits `d_j = A_j-K_j` are `8,29,115,455,1821`.

**Conjectural task:** find an exact characterization of all k in this interval, uniformly in odd j, without one k-row certificate per k. Do not assume the proposed observed formula for K_j is proved.

**Proof obligation:** derive explicit symbolic row classes Q_n(k) covering an entire candidate period, show closure under the P-row recurrence, check the first-period bridge symbolically, and prove boundary obstruction at K_j+1. The absence of a candidate transition is not enough if the case-split is incomplete.

## 2. Does a third universal run start support only a collapse case?

The repository certifies `k=A-1` for several third-position starts, where the nominal period is 3A but the least starting period is A. It does **not** rule out disconnected valid k ranges; don't claim global exclusion.

## 3. Necessity of universal run starts

Are there A outside the universal nonempty-run starts with genuine template T(k,A)? Existing negative scans do not prove a universal negative.

## 4. Finite-state refinement

The `B(k,m)^k` row-count bound is rigorous but loose. A distinct question is whether reachable full-state windows can be characterized to obtain useful period upper bounds uniform in k. A bound that is just exponential in k is not competitive with the observed affine regimes.

## Required negative controls

For every proposed uniform family: check k at lower boundary -1, upper boundary +1, suspected collapse k=A-1, small j exceptions, and values where the symbolic inequalities reverse. Report the *first* counterexample (n,k,A), not just fail/pass.
