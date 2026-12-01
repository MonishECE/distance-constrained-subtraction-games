# Verified fixed-parameter strengthening: immediate row periodicity

**Evidence type:** Exact finite computer-assisted proof (induction plus repeated-state window) for the listed parameters. Not a uniform symbolic theorem for every odd `j`. Not established as new relative to the wider literature.

## Statement

The repository uses `Q_n(k,1)` for the set of previous removals that make the state with `n` counters losing. For a certified template let

\[
p=2k+A+2.
\]

For each of the ten certified nontrivial intervals in groups `j=5,7,9,11,13`, write its smallest parameter as `k_min`.

**Computer-assisted proposition (finite groups).** For every certified integer `k` in these ten intervals with

\[
k\ge k_{\min}+7,
\]

the full rows satisfy

\[
\boxed{Q_{n+p}(k,1)=Q_n(k,1)\qquad\text{for all }n\ge0.}
\]

The proof for each fixed `k` is an exact equality of the first `k` rows with the rows displaced by `p`. The already established window-repetition lemma extends those `k` equalities to every heap size. This is stronger than periodicity of the initial-position P/N sequence alone.

## New certificate classification

The independent C++ replay contains 10,323 fixed-parameter witnesses. The program searches starting offsets in ascending order, so a saved `t=0` is the earliest possible witness.

- Exactly **10,251** records have `t=0`.
- Exactly **72** records have `t>0`.
- Two exceptional records belong to the small `j=3` group.
- In each of the ten other intervals, exactly the first **seven** parameters have `t>0`.

For the 70 early parameters in groups `j=5..13`, the *candidate full-row period `p` does not start at heap zero*. This does not prove that no different period starts at zero.

## Detailed counts

| `j` | `A` first family | Pure from zero | `A` second family | Pure from zero |
|---|---:|---:|---:|---:|
| 5 | 54 | 5 | 86 | 14 |
| 7 | 214 | 37 | 342 | 73 |
| 9 | 854 | 165 | 1366 | 307 |
| 11 | 3414 | 677 | 5462 | 1247 |
| 13 | 13654 | 2725 | 21846 | 5001 |

The count is exact for the listed finite intervals: `5+14+37+73+165+307+677+1247+2725+5001 = 10251`.

## More precise finite patterns

For every second-family interval in these groups, the first seven window starts, with `a=k_min`, are

`[a, a+1, a+1, a+1, a+1, a, a+1]`.

For every first-family interval with `j=9,11,13`, the first seven window starts are

`[2a-3, 2a-1, 2a+1, 2a+1, 2a+2, 2a-1, 2a+2]`.

The early groups `j=5,7` contain exceptions to this second expression. These are finite certificate identities, not symbolic game recurrences.

## Mathematical value

The large interior of each certified parameter interval needs only a period witness at `t=0`. The seven parameters nearest each lower boundary need a later witness. This suggests that the uniform proof should separate a stable interior from a short boundary layer.

**Open research question:** Can one prove, for every sufficiently large odd `j`, that the game has a seven-parameter boundary layer followed by immediate full-state periodicity? A proof would need a uniform formula for the first `k` rows and their displaced partners; the finite observed pattern alone does not establish it.

## Reproduction

Run `python tests/classify_immediate_periodicity.py` after the C++ replay has generated `artifacts/full_hierarchy_cpp_certificates.jsonl`. To regenerate the game evidence rather than analyze stored records, compile and run `src/replay_hierarchy_cpp.cpp` using `docs/REPLAY_CPP.md`. The Phase 6 fresh replay matches the old witness list byte for byte.
