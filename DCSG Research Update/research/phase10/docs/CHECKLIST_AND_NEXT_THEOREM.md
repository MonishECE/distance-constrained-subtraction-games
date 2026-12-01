# Phase 10 research checklist and the next proof target

**Current date:** November 22, 2026. **Status labels:** PROVED, COMPUTER-ASSISTED, TESTED, OPEN, BLOCKED.

| Research task | Status | Exact scope |
|---|---|---|
| Uniform first positive losing heap | **PROVED** | Theorem 10.1 for all runs satisfying its hypotheses and all eligible k |
| Three infinite first-loss families | **PROVED** | All odd j>=3, except family 1 uses a separate j=3 rule |
| Sharp adjacent lower failure | **PROVED** | k=2c-3 is a winning heap 2a when c>=2L+4 |
| Exact near-cap starting results k+2 to k+5 | **PROVED** | k>=13, using universal indicators near ceil(k/2) |
| Independent small direct/event comparison | **TESTED** | 43 k values, 241 universal rows, short run intervals |
| Higher first-loss family tests | **TESTED** | Group indices j=3 through 17, 96 individual higher-regime cases |
| Closed-form group arithmetic | **TESTED** | 300 group/type entries through j=201; symbolic derivation in the proof |
| Full three-residue P-position template | **OPEN** | A first losing heap does not prove every later loss |
| Symbolic upper endpoints K_j | **OPEN** | Requires full row formulas beyond first losing heap |
| Comprehensive literature originality comparison | **OPEN** | Exact theorem comparison required; Gurvich 2012 is prior work |
| Original paper integration and combined tests | **BLOCKED** | Full repository not available as a local clone in previous runs |
| GitHub branch update | **BLOCKED** | Prior GitHub API branch creation returned HTTP 403; main unchanged |

## The next theorem, one step at a time

**Target theorem 11 (not proved):** Find a symbolic formula for the **second** positive losing starting heap, after A. For the proven periodic regimes, it is `A+k+1`. A single first-loss formula is not enough to establish this claim.

Work in this order:

1. **Small regime:** Determine `Q_n(k)` for `A<=n<=A+k+1` when `A=14` and `10<=k<=13`. Use the row interval formula. Test one parameter at a time.
2. **Next two families:** Determine which row identities continue to hold for `A=54` and `A=86`. In the second family the predicted second loss does **not** persist for every `k<=A-1`. The exact dependency on k needs a proof.
3. **Write a bridge lemma:** If a repeated row block is obtained symbolically, state the exact finite-memory induction. Do not infer a full period from two losing starting heaps.
4. **Higher groups:** Apply only the proved row lemma to j=7,9,11,...; use large numerical checks to search for counterexamples.
5. **Upper bound:** Derive failure at `k=K_j+1` only after the required local rows are proved for all j.

## Important negative control

At `k=79`, the first positive losing heap is `A=86`, but the proposed three-residue formula fails at heap `n=492`. A program reproduces this counterexample. This shows that the Phase 10 first-loss theorem must not be advertised as a complete periodicity theorem.

## Student learning tasks

Each student should be able to explain the following:

- Why a move `r` can reach a losing child only when `r` is in the child's row.
- Why the unrestricted row permits only middle moves near `n/2`.
- Why the inequality involving `k` excludes small moves to new rows.
- Why the first losing heap is exactly `2a`.
- How the universal one-run start gives `k_min=2c-2`.
- Why the full periodic-template theorem is still open.

The students should check the proof against the primary sources and write their own submission materials. This research note is not an ISEF abstract or poster.
