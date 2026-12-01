# Phase 10, second step: the first four heaps after the move limit

**Status:** Symbolic formulas, checked independently. **Originality:** Not established.

Use the definitions in `FIRST_LOSS_THEOREM.md`. Fix `m=1` and `k>=13`. Set `t=ceil(k/2)`, `a=u(t)`, `b=u(t+1)`, and `c=u(t+2)`.

## The exact starting-position formulas

| Heap | When is it losing? |
|---|---|
| `k+2` | `k` is even, `a=1`, and `b=0` |
| `k+3` | `k` is odd, `a=1`, and `b=0` |
| `k+4` | `k` is even, `b=1`, and `c=0` |
| `k+5` | `k` is odd, `a=1`, `b=1`, and `c=0` |

All other starting positions in these four rows are winning.

## Proof method

At heap `n=k+h`, divide potential winning removals into two classes.

- If `r<h`, then the child heap `n-r` is larger than `k`. Use an earlier finite-game row.
- If `r>=h`, then the child heap is at most `k`. Use the universal row. For child sizes at least 5, the only possible removal sizes satisfy `|2r-n|<=1`. Thus there are at most two middle candidates.

Start with the proven Phase 8 row at heap `k+1`. Apply the exact row recurrence. For `h=2`, the only small removal is 1. For `h=3`, they are 1 and 2. For `h=4`, they are 1, 2, and 3. For `h=5`, they are 1, 2, 3, and 4. For `k>=13`, the middle intervals do not contain any of these small removals.

**For even `k=2t`:** At heap `k+2`, the middle removal is `t+1`. It exists exactly when `b=1`. The small removal 1 exists exactly when `(a,b)=(0,0)`. Thus the heap is losing only when `(a,b)=(1,0)`. At heap `k+3`, a middle removal exists when `b=1`. If `b=0`, small removal 1 exists. Hence the heap is always winning. Next, the same recurrence shows that heap `k+4` is losing exactly when `(b,c)=(1,0)`. Heap `k+5` is always winning.

**For odd `k=2t-1`:** At heap `k+2`, if `a=0` the small removal 1 exists; if `a=1` a middle removal exists. Hence the heap is always winning. At heap `k+3`, the middle removal exists exactly when `b=1`. Small removal 2 exists exactly when `a=0`. Small removal 1 is present only when `(a,b)=(0,0)`. Thus the heap is losing exactly when `(a,b)=(1,0)`. The recurrence shows that heap `k+4` is always winning and heap `k+5` is losing exactly when `(a,b,c)=(1,1,0)`.

### Exact small-move conditions for the last two rows

These conditions complete the case proof. They use only the rows at `k+1`, `k+2`, and `k+3`.

**Even `k=2t`, at `n=k+4`:** Small removal 1 reaches a losing row exactly when `b=c=0`. Small removal 2 does so exactly when `b=0`. Small removal 3 does so exactly when `a=b=0`. The middle removal `t+2` exists exactly when `c=1`. Consequently, no candidate exists exactly when `(b,c)=(1,0)`.

**Odd `k=2t-1`, at `n=k+4`:** Small removal 1 exists when `b=0`; small removal 2 exists when `a=b=0`; and small removal 3 exists when `a=0`. The middle removals are `t+1` (if `c=1`) and `t+2` (if `b=1`). Thus a candidate always exists. The row recurrence now gives, at `n=k+5`, small removal 1 exactly when `(a,b,c)=(1,0,0)`, small removal 2 exactly when `b=0`, no small removal 3, and small removal 4 exactly when `a=0`. The middle removal `t+2` exists if `c=1`. Hence the heap is losing exactly when `(a,b,c)=(1,1,0)`.

**Even `k=2t`, at `n=k+5`:** When `c=1`, the middle removal `t+3` is available. When `c=0,b=1`, small removal 1 is available. When `c=b=0`, small removal 2 is available. Thus the heap is always winning.

All these conditions require `k>=13`. This keeps the short moves outside the middle intervals.

These are finite case checks using the exact row identity. They do not assume a periodic template. The `test_early_strip.py` file checks the complete rows at `k+2` and `k+3` and all four starting outcomes for `k=13,...,3000`.

## A useful zero-run consequence

Suppose `u(a-1)=1` and `u(a)=0`, with `a>=8`. The following two adjacent parameters give the same losing initial heap `2a`:

- `k=2a-3`: the heap is `k+3`.
- `k=2a-2`: the heap is `k+2`.

There are two more possible parameters to the left:

- `k=2a-4`: heap `k+4=2a` is losing.
- `k=2a-5`: heap `k+5=2a` is losing if `u(a-2)=1`.

This explains the first few losing-heap cases near a zero-run start. The uniform first-loss theorem gives a larger, more useful interval for suitable one-runs.

## Important limits

These formulas concern only four specific heap sizes. They do not prove that all later starting outcomes repeat. A fixed-`k` row certificate or a new symbolic row argument is still required for the full three-residue template.
