#!/usr/bin/env python3
"""Exact finite witnesses for the six reported upper-boundary transitions.

Do not interpret these checks as a theorem for every odd j.
They run an independent event-driven recurrence. No CSV is loaded.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


from independent_hierarchy_audit import event_solver

# A_j from Theorem C. k=K_j is a certified full-interval upper endpoint
# for j=7,9,11,13; j=15,17 were endpoint probes (not full interval certificates).
GROUPS = [(7,342,313), (9,1366,1251), (11,5462,5007), (13,21846,20025), (15,87382,80099), (17,349526,320399)]


def in_row(code, s, k):
    if code == -1:
        return True
    if code == 0:
        return False
    z = code - 2
    lo = z // k + 1
    hi = z % k + 1
    return lo <= s <= hi


def decode(code, k):
    if code == -1:
        return ('FULL',)
    if code == 0:
        return ()
    z = code - 2
    lo,hi = z//k+1,z%k+1
    return tuple(range(lo,hi+1))


def potential_removals(codes, k, n):
    return [x for x in range(1,min(k,n)+1) if in_row(codes[n-x],x,k)]


def audit():
    out=[]
    for j,A,K in GROUPS:
        assert A==(2+8*(1<<j))//3
        prior_A=(2+8*(1<<(j-2)))//3
        assert A==4*prior_A-2
        b=prior_A-1
        h=A//2
        assert h==2*b+1
        for k in (K,K+1):
            p=2*k+A+2
            n_small=p+prior_A
            n_mid=p+h
            n_fail=p+A
            codes, starts=event_solver(k,1,n_fail)
            assert codes[p]==-1, (j,k,'Q_p not full')
            small=potential_removals(codes,k,n_small)
            mid=potential_removals(codes,k,n_mid)
            if k==K:
                assert small == [prior_A],(j,k,'small inner potential removals',small)
                assert mid == [b,h],(j,k,'middle inner potential removals',mid)
                assert decode(codes[n_small],k)==(b,b+1,b+2)
                assert codes[n_mid]==0
                assert starts[n_fail],(j,k,'boundary still in certified interval')
            else:
                assert prior_A in small and len(small)>=2,(j,k,small)
                assert mid == [h],(j,k,'middle outer potential removals',mid)
                assert codes[n_small]==0
                assert decode(codes[n_mid],k)==(h-1,h,h+1)
                assert not starts[n_fail],(j,k,'counterexample expected')
            out.append(dict(j=j,A=A,k=k,p=p,b=b,h=h,
                            small_P_reaching=small, mid_P_reaching=mid,
                            small_row=decode(codes[n_small],k),
                            mid_row=decode(codes[n_mid],k),
                            start_n=n_fail,start_losing=bool(starts[n_fail])))
    return out


if __name__=='__main__':
    records=audit()
    for rec in records:
        print('PASS:',rec)
    print(f'PASS: {len(records)} exact side-by-side finite row transitions; symbolic general case remains OPEN')
