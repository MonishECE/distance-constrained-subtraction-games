# A two-level obstruction at the second-position upper boundary

**Status:** One general conditional lemma is proved. Twelve exact finite boundary calculations pass. The parameter-uniform theorem is **OPEN**.

## 1. Define the symbols

Fix `m=1`. Let `Q_n(k)` be the set of preceding removals that make heap `n` a losing state. Let `B_n(k)` be the set of removals `r` that reach a losing state from an unrestricted start, before the previous-removal constraint applies:

\[
B_n(k)=\{r:1\le r\le\min(k,n),\ r\in Q_{n-r}(k)\}.
\]

We use `B_n` instead of `A_n` in this note to avoid confusion with the regime parameter `A`.

For a candidate regime parameter `A`, set

\[
p=2k+A+2,\qquad N=p+A,\qquad h=A/2.
\]

## 2. A proved conditional obstruction

**Lemma.** Let `A` be a positive even integer and let `1<=h=A/2<=k`. If

\[
h\in Q_{p+h}(k),
\]

then the unrestricted start with `N=p+A` is winning. Therefore the three-residue template `T(k,A)` is false.

**Proof.** Remove `h` counters from `N`. The remaining heap is

\[
N-h=p+A-h=p+h.
\]

The child's preceding removal is `h`. The stated membership means that the child is a losing state. Thus the first move wins. But the template predicts that `N` is losing because `N mod p=A`. This gives a contradiction. \(\square\)

**Limit:** The lemma gives a failure when the row membership is true. It does not prove that the template holds when the membership is false.

## 3. A group-to-group identity

For odd `j>=7`, define

\[
A_j=\frac{2+8\cdot2^j}{3}.
\]

Then

\[
A_j=4A_{j-2}-2.
\]

Set `b=A_{j-2}-1` and `h=A_j/2`. Hence `h=2b+1`.

This is a proved algebraic identity. It links the current regime to the preceding regime. It does not alone prove a transition in game outcomes.

## 4. New independent finite observations

For `j=7,9,11,13,15,17`, write `K` for the reported upper endpoint and evaluate each recurrence at `k=K` and `k=K+1`. The first four groups have full certified intervals. For `j=15,17`, the repository reports endpoint probes, not full-interval certification. The independent test obtains:

| `j` | `A_j` | `b` | `h` | `B_(p+h)` at `k=K` | `B_(p+h)` at `k=K+1` |
|---:|---:|---:|---:|---|---|
| 7 | 342 | 85 | 171 | `{85,171}` | `{171}` |
| 9 | 1,366 | 341 | 683 | `{341,683}` | `{683}` |
| 11 | 5,462 | 1,365 | 2,731 | `{1,365,2,731}` | `{2,731}` |
| 13 | 21,846 | 5,461 | 10,923 | `{5,461,10,923}` | `{10,923}` |
| 15 | 87,382 | 21,845 | 43,691 | `{21,845,43,691}` | `{43,691}` |
| 17 | 349,526 | 87,381 | 174,763 | `{87,381,174,763}` | `{174,763}` |

At `k=K`, the two potential removals differ by `b+1>2`. Thus `Q_(p+h)` is empty.

At `k=K+1`, only `h` is P-reaching. Thus `Q_(p+h)=[h-1,h+1]`. The conditional lemma gives the failure at `N=p+A_j`.

### A second level of the change

Let `u=A_{j-2}=b+1`. The same tests show:

\[
B_{p+u}(K)=\{u\},\qquad Q_{p+u}(K)=[u-1,u+1].
\]

At `k=K+1`, extra P-reaching removals appear at `p+u`. This makes `Q_(p+u)` empty. The removal `b` then stops reaching a losing state at `p+h`.

The exact extra removals at `k=K+1` are:

| `j` | Extra P-reaching removals at `p+u` |
|---:|---|
| 7 | 200, 201 |
| 9 | 798 |
| 11 | 3,187, 3,188 |
| 13 | 12,744, 12,745 |
| 15 | 50,974 |
| 17 | 203,891, 203,892 |

These are exact finite observations, not a proved symbolic formula.

## 5. Proof task

To prove the general upper-endpoint claim, the students can try to establish the following for every eligible `j`:

1. At `k=K_j`, show `B_(p+h)={b,h}`.
2. At `k=K_j+1`, show `B_(p+h)={h}`.
3. Prove the earlier change in `Q_(p+u)` by a symbolic formula. Link `u=A_{j-2}` to the smaller regime.
4. Prove the proposed template on **every** `k` from the stated lower endpoint through `K_j`. The adjacent failure alone does not prove this.
5. Check all base cases and the exceptions `j=3,5`.

**Executable evidence:** `tests/upper_boundary_obstruction_audit.py`.

**Main warning:** The proof of the conditional lemma does not make the finite observations universal. The open work is the symbolic derivation of the row membership for all groups.
