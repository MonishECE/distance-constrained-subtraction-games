"""Independent small and universal checks: no original-repository imports.

Calculates the finite game with k>max heap size; its Q_n rows reproduce
universal Q_n for previous removals whose values lie in [1,k].
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from independent_hierarchy_audit import event_solver


def audit_universal(limit=3000):
    k=limit+2
    code, _=event_solver(k,1,limit)
    r=[1 if v!=0 else 0 for v in code]
    expected_base=[1,1,1,1,1,0,1,0,1,1]
    assert r[:10]==expected_base,(r[:10],expected_base)
    for n in range(5,limit+1):
        if r[n]:
            want=1+(n-2)*k+(n+1)
            assert code[n]==want,(n,code[n],want)
    for n in range(10,limit+1):
        a=n//2
        want=(1-r[a]) if n%2==0 else (1-max(r[a],r[a+1]))
        assert r[n]==want,('recurrence',n)
    count=0
    for j in range(3,25,2):
        for idx in (0,1,2):
            power=2**j
            if idx==0: start=(2+5*power)//3; length=(power//2-1)//3
            elif idx==1: start=(2+8*power)//3; length=(2*power-1)//3
            else: start=(2+11*power)//3; length=(5*power-1)//3
            end=start+length-1
            if start>limit or end>limit: continue
            assert all(r[x]==1 for x in range(start,end+1)),(j,idx,'interior')
            assert r[start-1]==0 and r[end+1]==0,(j,idx,'maximal')
            count+=1
    return limit,count


def audit_trivial_family():
    for k in (1,2,5,10):
        for m in (k-1,k,k+3):
            codes,starts=event_solver(k,m,5*k+20)
            assert all(x==-1 for x in codes),(k,m)
            assert starts[0]==1 and not any(starts[1:]),(k,m)
    return 12


if __name__=='__main__':
    print('universal recurrence and run checks:',audit_universal())
    print('no-next-move family parameter checks:',audit_trivial_family())
    print('PASS: independent tests, not a new symbolic proof')
