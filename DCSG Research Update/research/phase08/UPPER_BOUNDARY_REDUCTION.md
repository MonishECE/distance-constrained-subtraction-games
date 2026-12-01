# Phase 8: upper-endpoint research

**Main result status:** The general endpoint law is **OPEN**. The calculations below give finite proofs at specified parameters and exact algebraic reductions.

## 1. Define the proposed family

Use the distance rule `m=1`. Let `j>=7` be odd. Define

\[
u=\frac{2+2^{j+1}}{3},\qquad A=4u-2=\frac{2+8\cdot2^j}{3}.
\]

The value `u` is the second universal run start in group `j-2`. The value `A` is the proposed second run start in group `j`.

For a maximum removal `k`, define

\[
p=2k+A+2=2k+4u,\quad h=A/2=2u-1,\quad N=p+A.
\]

The candidate template is

\[
\mathcal T(k,A):\quad P_0(n;k)\iff n\bmod p\in\{0,A,k+A+1\}.
\]

The source project proposes, but does not prove uniformly, the endpoint

\[
K_j=\begin{cases}
(11\cdot2^{j+1}+1)/9,&j\equiv1\pmod6,\\
(11\cdot2^{j+1}-5)/9,&j\equiv3\pmod6,\\
(11\cdot2^{j+1}+7)/9,&j\equiv5\pmod6.
\end{cases}
\]

The case `j=25` was not among the probes in the Phase 7 research notes.

## 2. Algebraic reduction of the candidate boundary

Set `k*=K_j+1`. Elementary algebra converts the proposed endpoint equation into

| `u mod 3` | `k*` | Candidate extra removals `E(u)` |
|---|---|---|
| `2` | `floor(11u/3)-1` | `{floor(7u/3), ceil(7u/3)}` |
| `0` | `11u/3-2` | `{7u/3}` |
| `1` | `floor(11u/3)` | `{floor(7u/3), ceil(7u/3)}` |

The table is an **algebraic restatement** of the conjectured endpoint. It is not a proof that the game selects this value of `k`.

Let

\[
C=G_{j+2,0}=\frac{2+5\cdot2^{j+2}}{3}.
\]

The run-start formulas give the exact identity `C=10u-6`. For each proposed extra removal `e` in `E(u)`, the child of heap `p+u` has size `p+u-e=2k*+5u-e`.

Substitution gives these exact positions:

| `u mod 3` | Child indices of the extra removals |
|---|---|
| `2` | `C+3` and `C+4` |
| `0` | `C+2` |
| `1` | `C+4` and `C+5` |

**Interpretation:** To explain the candidate upper boundary, study losing-state rows at 2–5 positions after a known universal run start. These are still rows of the *finite* game. Do not replace them with universal rows without a proof.

## 3. Exact conditional failure criterion

Write

\[
B_x(k)=\{r:1\le r\le\min(k,x),\ r\in Q_{x-r}(k)\}.
\]

Assume `h<=k`. The interval theorem gives the equivalence

\[
h\in Q_{p+h}(k)\quad\Longleftrightarrow\quad
B_{p+h}(k)\subseteq\{h-1,h,h+1\}.
\]

If either condition holds, remove `h` counters from the unrestricted start `N=p+A`. The next state is `(p+h,h)`, which is losing. Thus `N` is winning. The template predicts that `N` is losing because `N mod p=A`. The template is false.

**Proof status: PROVED.** This is a necessary obstruction. It does not prove the template for a smaller `k`.

## 4. Finite evidence from ten groups

An independent ring-buffer event solver checked the candidate at `k=K_j` and the next parameter `k=K_j+1` for every odd `j` from `7` through `25`.

| `j` | `u` | `A` | Candidate `K_j` | Extra removals at `K_j+1` |
|---:|---:|---:|---:|---|
| 7 | 86 | 342 | 313 | 200, 201 |
| 9 | 342 | 1,366 | 1,251 | 798 |
| 11 | 1,366 | 5,462 | 5,007 | 3,187, 3,188 |
| 13 | 5,462 | 21,846 | 20,025 | 12,744, 12,745 |
| 15 | 21,846 | 87,382 | 80,099 | 50,974 |
| 17 | 87,382 | 349,526 | 320,399 | 203,891, 203,892 |
| 19 | 349,526 | 1,398,102 | 1,281,593 | 815,560, 815,561 |
| 21 | 1,398,102 | 5,592,406 | 5,126,371 | 3,262,238 |
| 23 | 5,592,406 | 22,369,622 | 20,505,487 | 13,048,947, 13,048,948 |
| 25 | 22,369,622 | 89,478,486 | 82,021,945 | 52,195,784, 52,195,785 |

In every tested group, exact arithmetic and the game recurrence give the same transition:

- At `k=K_j`, `B_(p+u)={u}` and `B_(p+h)={u-1,h}`.
- At `k=K_j+1`, `B_(p+u)={u} union E(u)` and `B_(p+h)={h}`.
- At `k=K_j+1`, the first mismatch with the candidate template is `n=N=p+A`.

These are **EXACT FINITE OBSERVATIONS**, except where an independent finite-window induction certificate is also supplied for a specific `k`.

### Local affine rows at `k=K_j+1`

Let `q=floor(7u/3)`. The observed finite-game rows near `C` have a simple shape:

| `u mod 3` | Rows supported by exact tests |
|---|---|
| `2` | `Q_(C+d)=[q-4+d,q-2+d]` for `d=0..6` |
| `0` | `Q_(C+d)=[q-4+d,q-2+d]` for `d=0,1,2`; empty for `d=3..6` |
| `1` | `Q_(C+d)=[q-5+d,q-3+d]` for `d=0..6` |

Do not extrapolate these formulas to all `j` without proof. The rows depend on the finite maximum removal `k`.

## 5. A new computer-assisted result at `j=25`

Set `j=25`, so `A=89,478,486`.

The proposed lower and upper parameters are

\[
k_{\min}=61,516,458,\qquad K_{25}=82,021,945.
\]

The independent `certify_window.cpp` checks a complete `k`-row equality and the exact starting-position bridge for each parameter:

| Fixed `k` | Candidate period `p` | Repeated-row start `t` | Last bridge index | Status |
|---:|---:|---:|---:|---|
| 61,516,458 | 212,511,404 | 61,516,458 | 335,544,319 | **COMPUTER-ASSISTED PROOF** |
| 82,021,945 | 253,522,378 | 0 | 335,544,322 | **COMPUTER-ASSISTED PROOF** |

The exact mathematical induction behind the certificates is already established in the repository. The candidate periods are the least positive starting periods because `k != A-1` and the three-residue period-collapse lemma applies.

For `k=82,021,946`, the independent solver finds the first candidate-template mismatch at

\[
N=343,000,866=p+A.
\]

The removal `h=44,739,243` reaches the losing full-state row `Q_(p+h)=[h-1,h+1]`. This proves that the proposed template is false at that `k`.

The lower-adjacent parameter `k=61,516,457` fails at heap `n=61,516,458` by the proved first-restricted-heap theorem. The universal sequence gives `r(30,758,229)=0`.

**Limits:** The intermediate `k` values have not been certified. These two endpoint certificates do not establish one continuous valid interval. They also do not establish the proposed `K_j` formula for every `j`.

## 6. The missing symbolic proof

The boundary equation remains OPEN. A complete general proof needs:

1. **Local row lemma:** Prove the affine rows near `C=G_(j+2,0)` for every odd `j>=7`, using the finite-game recurrence.
2. **Candidate exclusion lemma:** Show that no other removals enter `B_(p+u)` or `B_(p+h)` in the required ranges.
3. **Upper failure lemma:** Use these row identities to prove that `B_(p+h)` lies in `[h-1,h+1]` at `k=K_j+1`.
4. **Positive interval theorem:** Prove the proposed template for *every* `k` from the lower endpoint through the proposed upper endpoint, for every eligible `j`. A single boundary calculation does not prove this.
5. **Period and uniqueness:** Prove the exact least period; if claiming global maximality, rule out additional disconnected ranges.
6. **Exceptions:** Treat `j=3` and `j=5` separately. Their first failures have different forms.

A useful proof strategy is to divide a proposed period into intervals. Give a formula for `Q_n(k)` in each interval. Prove the formulas by substitution into the exact interval recurrence. Then show that the partition stays valid when `j` increases by two.

The arithmetic identities `A_j=4A_(j-2)-2` and `C=10u-6` help identify the needed intervals. They do not prove the interval invariant by themselves.

## 7. Verification controls

Run `python phase8_verify.py` to regenerate `phase8_verification.json`.

The suite uses an independent full-array solver for eight groups and a streaming solver for all ten groups. The full-state row-window certificates at `j=25` use a separate verifier. The small-game theorem is checked by a direct Boolean solver.

A passed numerical test is not a uniform mathematical proof. The exact computer-assisted proofs at the two `j=25` parameter values use a proved induction bridge. This is why they cover infinitely many heap sizes at those *fixed* parameters.
