"""Independent regression test, not a replacement for the original certificates.
Run: python tests/independent_b_audit.py
Uses standard Python, exact Boolean recurrence, and no repository imports.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


B_T = {58:58,59:59,60:59,61:59,62:59,63:58,64:59,
       65:0,66:0,67:0,68:0,69:0,70:0,71:0,72:0,73:0,74:0,75:0,76:0,77:0,78:0}

def direct_solver(k: int, m: int, horizon: int):
    """Return all exact losing-state rows and unrestricted losing-start flags."""
    q = [set(range(1,k+1))]
    starts = [True]
    for n in range(1,horizon+1):
        target = {r for r in range(1, min(k,n)+1) if r in q[n-r]}
        starts.append(not bool(target))
        row = {s for s in range(1,k+1)
               if not any(abs(r-s)>m for r in target)}
        q.append(row)
    return q, starts

def interval_solver(k: int, m: int, horizon: int):
    q = [set(range(1,k+1))]
    starts = [True]
    for n in range(1,horizon+1):
        target = [r for r in range(1, min(k,n)+1) if r in q[n-r]]
        starts.append(not bool(target))
        if not target:
            row = set(range(1,k+1))
        else:
            lo = max(1,max(target)-m)
            hi = min(k,min(target)+m)
            row = set(range(lo,hi+1))
        q.append(row)
    return q, starts

def audit_small():
    tested = 0
    for k in range(1,13):
        for m in range(6):
            x = direct_solver(k,m,120)
            y = interval_solver(k,m,120)
            assert x == y, (k,m)
            tested += 1
    return tested

def audit_B():
    checked = 0
    for k,t in B_T.items():
        p=2*k+88
        bound = max(t+k+p-1, t+p+k-1)
        rows, starts = interval_solver(k,1,bound)
        assert all(rows[t+i] == rows[t+p+i] for i in range(k)), (k,"window")
        residues={0,86,k+87}
        bad = [n for n in range(bound+1) if starts[n] != (n%p in residues)]
        assert not bad, (k,"bridge",bad[:3])
        # A shorter positive period of the residue indicator would preserve R under translation.
        assert all({(x+d)%p for x in residues} != residues for d in range(1,p)), (k,"least period")
        checked+=1
    return checked

def audit_boundaries():
    out={}
    for k in [57,79]:
        p=2*k+88
        _, starts=interval_solver(k,1,max(3*p,600))
        residues={0,86,k+87}
        bad=[n for n,v in enumerate(starts) if v != (n%p in residues)]
        assert bad, (k,"expected counterexample")
        out[k]=bad[0]
    assert out == {57:58,79:492}, out
    return out

if __name__ == '__main__':
    print('small independent direct/interval cross-checks:',audit_small())
    print('Theorem B finite window+bridge checks:',audit_B())
    print('first adjacent-template mismatches:',audit_boundaries())
    print('PASS; independent finite checks, not a new parameter-uniform proof')
