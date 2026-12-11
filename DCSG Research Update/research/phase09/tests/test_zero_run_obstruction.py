#!/usr/bin/env python3
"""Exact first-restricted-heap obstruction and logarithmic-time counting.

This is independent of the repository's finite-game solvers and certificates.
It uses the proved universal binary recurrence.  It does not establish the
candidate template on parameters that pass the obstruction.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

from functools import lru_cache

BASE=(1,1,1,1,1,0,1,0,1,1)

@lru_cache(None)
def r(n):
    if n<10:return BASE[n]
    t=n//2
    return 1-r(t) if n%2==0 else 1-max(r(t),r(t+1))

def pair(n):
    return r(n),r(n+1)

def transition(state,digit):
    a,b=state
    return (1-a,1-max(a,b)) if digit==0 else (1-max(a,b),1-b)

def first_heap_losing(k):
    assert k>=9
    if k%2:return r((k+1)//2)==0
    t=k//2
    return pair(t)==(0,0)

def forbidden_count(A):
    """Number of k in [9,A-2] excluded by losing heap k+1; O(log A)."""
    if A<11:return 0
    T_odd=(A-1)//2
    T_even=(A-2)//2
    total=0
    for base in range(5,10):
        seed=pair(base)
        prefix=bin(base)[2:]
        for bound,kind in ((T_odd,'odd'),(T_even,'even')):
            if bound<base:continue
            limit=bin(bound)[2:]
            for size in range(len(prefix),len(limit)+1):
                if size==len(limit):
                    lead=limit[:len(prefix)]
                    if prefix>lead:continue
                    tight=(prefix==lead)
                else:
                    tight=False
                counts={(seed,tight):1}
                for pos in range(len(prefix),size):
                    nxt={}
                    for (state,t),cnt in counts.items():
                        for bit in (0,1):
                            if t and bit>int(limit[pos]):continue
                            nt=t and bit==int(limit[pos])
                            key=(transition(state,bit),nt)
                            nxt[key]=nxt.get(key,0)+cnt
                    counts=nxt
                for (state,_),cnt in counts.items():
                    a,b=state
                    if kind=='odd' and a==0:total+=cnt
                    if kind=='even' and a==b==0:total+=cnt
    return total

def zero_runs(limit):
    out=[]; start=None
    for t in range(5,limit+2):
        if t<=limit and r(t)==0:
            if start is None:start=t
        elif start is not None:
            out.append((start,t-1)); start=None
    return out

def test():
    for n in range(5,100000):
        for bit in (0,1):
            assert transition(pair(n),bit)==pair(2*n+bit),(n,bit)
    for A in range(11,601):
        brute=sum(first_heap_losing(k) for k in range(9,A-1))
        fast=forbidden_count(A)
        assert brute==fast,(A,brute,fast)
        runs=zero_runs((A-1)//2+1)
        blocked=set()
        for a,b in runs:
            blocked.update(range(max(9,2*a-1),min(A-2,2*b-1)+1))
        assert blocked=={k for k in range(9,A-1) if first_heap_losing(k)},A
    for j in range(3,102,2):
        A=(2+8*(1<<j))//3
        expected=(1<<j)-(j+9)//2
        assert forbidden_count(A)==expected, (j,A,forbidden_count(A),expected)
    for A in (21846,89478486):
        print(f'A={A} exact first-heap exclusions in k=9..A-2: {forbidden_count(A):,}')
    print('PASS: binary-state transitions 5..99,999; fast counts A=11..600; zero-run intervals; exact group-count formula for 50 odd j values (3..101)')

if __name__=='__main__':test()
