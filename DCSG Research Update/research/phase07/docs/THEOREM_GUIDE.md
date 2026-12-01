# Theorems A, B, C: three-layer interpretation

This is a *research interpretation*, not a replacement for canonical TeX proofs. Source: `paper/theorems/theorem_A.tex`, `theorem_B.tex`, `theorem_C.tex` on the public repository's `main` as inspected 2026-11-19.

## A. Interval rows and eventual periodicity

**Plain English.** To determine whether a position is losing after a previous removal, we do not need to inspect every legal move separately. We can first list the moves that would leave a losing state; the losing previous-removal values form a single interval. Once we know enough previous rows, future rows are determined. Because only finitely many distinct windows exist, a window eventually repeats forever.

**Mathematics.** `Q_n={s:(n,s) is P}` and `A_n={r:1<=r<=min(k,n), r∈Q_{n-r}}`. Then `Q_n={1,...,k}` for `A_n=∅`; otherwise `Q_n=[max(1,max A_n-m),min(k,min A_n+m)]∩Z`. For fixed `k,m`, the sequence of `Q_n` is ultimately periodic.

**Proof in steps.** A candidate removal `r∈A_n` wins from `(n,s)` iff `|r-s|>m`. To be losing, *every* candidate must violate this, hence `max(A_n)-m <= s <= min(A_n)+m`, intersected with `1<=s<=k`. `Q_n` then depends on the last k rows. Deterministic finite-state dynamics makes the sequence ultimately periodic. See `paper/theorems/theorem_A.tex` for complete source proof and `FINITE_STATE_BOUND.md` for a refinement.

## B. Certified 21-parameter periodic regime

**Plain English.** For `m=1` and `58<=k<=78`, losing starting heaps repeat in a three-residue pattern. These are 21 individually checked parameter values. The proof is genuinely infinite in heap size because a finite repeated row window is followed by induction; it is not a proof for infinitely many k.

**Mathematics.** Initial P iff `n mod (2k+88) ∈ {0,86,k+87}`; least period `2k+88`.

**Proof in steps.** For each k, check k consecutive equal P-rows starting at t and t+p (p=2k+88); this is the induction base. Future rows agree by the k-step recurrence. Check all unrestricted initial outcomes through `t+k+p-1` to bridge from state-periodicity to the initial positions; then the template holds for all n. The 3-residue stabilizer calculation proves minimality unless the residues form an equally spaced coset, which does not occur here. The source provides all 21 t values; `independent_b_audit.py` independently reruns every window and bridge.

## C. Universal game and finite parameter regimes

**Plain English.** Without a maximum removal, the nonempty previous-state rows obey a compact binary recursion. Their maximal runs can be described by closed formulas. The run starts organize observed finite-k templates. Those templates have been proved separately by exact certificates over 12 **finite** parameter intervals, while the uniform symbolic parameter theorem and upper endpoint formula remain open.

**Mathematics.** For the unrestricted `D(∞,1)`, define `r(n)=1` iff universal `Q_n` nonempty. For n≥10, `r(2a)=1-r(a)` and `r(2a+1)=1-max(r(a),r(a+1))` (a≥5). A finite-k candidate template has `p=2k+A+2` and residues `0,A,k+A+1`. The independent endpoint audit confirms 22 distinct endpoint certificates with repeated-window induction and finite bridge checks.

**Proof in steps.** For large n, a P-reaching removal is either the complete-heap removal n or a midpoint candidate. The midpoint has to be within one unit of the remaining heap size (because universal nonempty rows are three-element intervals around their heap sizes). This parity split yields the binary recursion. The run hierarchy then uses the doubling relationship between runs of zeros and ones. Finite-k regimes are proved by the same finite-window lemma as B, with *different numerical certificates*. See `paper/theorems/theorem_C.tex` for the detailed symbolic proof; `independent_universal_audit.py` tests its finite predictions independently.

## Precision warning

* `Rows eventually periodic` ≠ `starts purely periodic from n=0`.
* `A period p` ≠ `p is the least period`.
* `21 k values` or `10323 parameter pairs` ≠ `all k`.
* `Adjacent parameters fail` ≠ `every other parameter fails`.
* `A proposed upper endpoint agrees with data` ≠ `the endpoint formula is proved`.
