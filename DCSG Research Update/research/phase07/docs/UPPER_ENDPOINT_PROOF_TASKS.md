# Upper-endpoint proof tasks

**Status: open.** The checks below are proof tasks. They are not established theorems.

## Terms

- `j` is an odd group index, with `j >= 7`.
- `A_j = (2 + 8*2^j)/3` is the second run start.
- `K_j` is the proposed upper end of the second parameter interval.
- `d_j = A_j - K_j` is the upper deficit.
- `Q_n(k)` contains the previous removals that make a full game state losing.
- `B_n(k) = {r : 1 <= r <= min(k,n) and r in Q_(n-r)(k)}`.
- `p = 2*k + A_j + 2`, `h = A_j/2`, and `u = A_(j-2)`.

## Proved result

The interval theorem gives an exact formula for `Q_n(k)` from the minimum and
maximum elements of `B_n(k)`.

The conditional upper-boundary lemma says this:

If `h in Q_(p+h)(k)`, the starting heap `p+A_j` is winning.
The proposed three-residue template says it is losing.
Therefore the template fails for this `k`.

This lemma proves only a failure condition. It does not show that the template
is true for any smaller value of `k`.

## Four obligations for a uniform theorem

1. **Prove the endpoint formula.** Give an exact expression for `K_j`. Show
   that it is an integer for each allowed `j`. The proposed expression is
   listed in `ENDPOINT_CONJECTURE_AUDIT.md`. Its arithmetic agreement with
   available data is not a proof of game outcomes.
2. **Prove the failure above the endpoint.** Show that
   `h in Q_(p+h)(K_j+1)` for every allowed `j`. A direct move then disproves
   the template at `K_j+1`.
3. **Prove the positive interval.** For each integer `k` from the stated lower
   endpoint to `K_j`, prove the exact `k`-row window and complete bridge.
   A uniform inductive row description is needed. Checking only the interval
   endpoints is not sufficient.
4. **Check exceptions and disconnected ranges.** The observations for
   `j=3,5` have other failure modes. Even if both adjacent values fail, this
   does not show that another valid range cannot occur elsewhere.

## Candidate row invariant to investigate

The finite checks for `j=7,9,11,13,15,17` show a two-level change.
At `k=K_j`, the set `B_(p+h)(k)` contains two distant removals.
At `k=K_j+1`, the smaller removal disappears.
This change makes `Q_(p+h)` nonempty and gives the upper counterexample.

To make a symbolic proof, first derive a row formula for the earlier state
`p+u`. Then show that the formula is stable when `j` changes to `j+2`.
Use `A_j = 4*A_(j-2) - 2` to connect the groups.
The main difficulty is that row membership is not monotone in `k`.

## Rejection tests

Before accepting any proposed formula:

- Check the base groups `j=7,9,11` without relying on the target formula.
- Check the last valid parameter and the first invalid parameter.
- Check the entire induction bridge. Do not stop after one period.
- Run independent event-driven and direct recurrences for small cases.
- Separate an infinite mathematical proof from a large finite replay.

**Student research work:** The team must derive, check, and write its own
final argument. Keep all failed attempts and counterexamples in the research log.
