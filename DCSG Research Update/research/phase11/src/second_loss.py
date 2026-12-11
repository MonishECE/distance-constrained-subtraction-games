"""Independent second-loss proof witnesses for distance-constrained subtraction games.

The proposed theorems are symbolic. This file checks stated inequalities and
produces explicit winning-reply witnesses. It does NOT assert novelty.
Python 3.10+. No third-party dependencies.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

from dataclasses import dataclass
from functools import lru_cache

SEED = (1, 1, 1, 1, 1, 0, 1, 0, 1, 1)

@lru_cache(maxsize=None)
def universal_one(n: int) -> int:
    """Universal binary outcome, evaluated in O(log n) recursive depth."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n < len(SEED):
        return SEED[n]
    t = n // 2
    if n % 2 == 0:
        return 1 - universal_one(t)
    return 1 - max(universal_one(t), universal_one(t+1))

@dataclass(frozen=True)
class Regime:
    family: int
    j: int
    x: int
    A: int
    k_low: int
    k_high: int
    run_start: int
    run_stop: int  # exclusive


def regime(j: int, family: int) -> Regime:
    """Symbolically proven second-loss ranges (family 1 only a subrange)."""
    if j < 3 or j % 2 != 1 or family not in (0, 1, 2):
        raise ValueError("odd j>=3, family 0,1,2")
    x = 1 << j
    if family == 0:
        A = (5*x+2)//3
        lo = (4*x-2)//3
        hi = A-1
        start = (11*x+8)//12      # Family 1 one-run at the same j
        stop = (4*x+1)//3
    elif family == 1:
        if j < 5:
            raise ValueError("the partial family-1 theorem begins at j=5")
        A = (8*x+2)//3
        lo = (11*x-4)//6
        hi = 2*x-3
        start = (5*x+2)//3       # Family 2 one-run at the same j
        stop = (11*x+2)//6
    else:
        A = (11*x+2)//3
        lo = (10*x-2)//3
        hi = A-1
        start = (8*x+2)//3      # Family 0 one-run at j+2
        stop = (10*x+1)//3
    assert lo <= hi < A and A % 2 == 0 and lo % 2 == 0
    return Regime(family, j, x, A, lo, hi, start, stop)


def critical_pairs(k: int):
    """Pairs (d,r) with d+r=k+1 and |d-r|<=1."""
    if k < 1:
        raise ValueError("k must be positive")
    return [(d, k+1-d) for d in range(max(1,k//2), min(k,k//2+1)+1)
            if abs((k+1-d)-d)<=1]


def midpoint_witness(R: Regime, k: int, d: int, r: int):
    """A move q at child heap A+d defeating the candidate last removal r.

    For family 2 at the first lower-boundary pair, use the LOWER midpoint.
    Otherwise use the upper midpoint. Return q, remaining-child-heap v.
    """
    if not (R.k_low <= k <= R.k_high and d+r==k+1 and abs(d-r)<=1):
        raise ValueError("parameter outside proven range or pair not critical")
    n = R.A+d
    if R.family == 2 and k==R.k_low and d==k//2:
        q=n//2
    else:
        q=(n+1)//2
    v=n-q
    return q, v


def check_witness(R: Regime, k: int, d: int, r: int,
                  check_actual_bit=True):
    """Check the algebraic and universal-sequence obligations exactly."""
    q, v = midpoint_witness(R,k,d,r)
    if not (1<=q<=k and 1<=v<=k and abs(q-v)<=1 and q-r>=2):
        raise AssertionError((R,k,d,r,"illegal witness",q,v))
    if not (R.run_start<=v<R.run_stop):
        raise AssertionError((R,k,d,r,"outside proven one-run",q,v))
    if check_actual_bit and universal_one(v)!=1:
        raise AssertionError((R,k,d,r,"universal indicator zero",q,v))
    return q,v


def direct_solver(k: int, limit: int):
    """Explicit state sets. Independent of interval/event arithmetic."""
    if k<1 or limit<0: raise ValueError("bad limits")
    rows=[set(range(1,k+1))]
    losing=[0]
    for n in range(1, limit+1):
        reaching={r for r in range(1,min(k,n)+1) if r in rows[n-r]}
        if not reaching: losing.append(n)
        rows.append({s for s in range(1,k+1)
                     if all(abs(s-r)<=1 for r in reaching)})
    return rows,losing


def event_solver(k: int, limit: int):
    """Interval/event-state propagation (independent of direct set solver)."""
    if k<1 or limit<0: raise ValueError("bad limits")
    low=[0]*(limit+1); high=[0]*(limit+1); count=[0]*(limit+1)
    rows=[None]*(limit+1)
    losing=[]
    for n in range(limit+1):
        if count[n]==0:
            lo,hi=1,k
            losing.append(n)
        else:
            lo=max(1,high[n]-1)
            hi=min(k,low[n]+1)
            if lo>hi:continue
        rows[n]=(lo,hi)
        for r in range(lo,min(hi,limit-n)+1):
            nxt=n+r
            if count[nxt]==0: low[nxt]=high[nxt]=r
            else:
                if r<low[nxt]:low[nxt]=r
                if r>high[nxt]:high[nxt]=r
            count[nxt]+=1
    return rows,losing


def second_positive_loss(k: int, limit: int):
    _,losing=event_solver(k,limit)
    positives=[n for n in losing if n>0]
    return positives[1] if len(positives)>1 else None
