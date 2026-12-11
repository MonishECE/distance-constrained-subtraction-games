"""Independent fixed-parameter audit for the family-0 third-loss proof.

Symbolic proof lives in docs/THIRD_LOSS_FAMILY0.md and the TeX appendix.
The tests are finite crosschecks, not substitutes for those proofs.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import json, sys, random, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from second_loss import regime, event_solver, direct_solver, critical_pairs, universal_one

start=time.monotonic()
result={'phase':11,'focus':'uniform family-0 third positive losing heap','status':'RUNNING',
        'counts':{},'negative_controls':[]}
full=0; stripe=0; gap=0; center=0; direct=0
rng=random.Random(110013)
for j in (3,5,7,9,11):
    R=regime(j,0)
    x=R.x; A=R.A
    a1=(4*x+1)//3
    # Existing universal run hierarchy: zero gap from a1 to A-1.
    for v in range(a1,A):
        assert universal_one(v)==0,(j,v,'zero-run gap wrong')
    for k in range(R.k_low,R.k_high+1):
        # Fully verify groups up through j=9; at j=11 sample fixed k.
        if j==11 and k not in {R.k_low,R.k_low+1,(R.k_low+R.k_high)//2,R.k_high-1,R.k_high}:
            continue
        C=A+2*k+2
        rows, loss=event_solver(k,C)
        losses=[n for n in loss if n>0]
        assert losses==[A,A+k+1,C],(j,k,losses[:5])
        full+=1
        # The pre-A row upper bound used in the symbolic stripe proof.
        for n in range(k+1,A):
            Q=rows[n]
            if Q is not None:
                assert Q[1] <= (n+1)//2+1, (j,k,n,Q,'pre-A bound')
        # Empty central band; a midpoint witness is explicit at each band row.
        for t in range(x//2, 5*x//8+2):
            n=A+t
            assert rows[n] is None,(j,k,t,rows[n],'expected empty center')
            q=(n+1)//2; v=n-q
            assert q<=k and v<=k and universal_one(v)==1 and q-t>=3
            gap+=1
        # A diagonal row strip. Each row is proved from the recurrence.
        for h in range(x, min(k,5*x//4+1)+1):
            assert rows[A+h]==(h-1,min(k,h+1)),(j,k,h,rows[A+h])
            stripe+=1
        # The third-loss witness only needs the diagonal strip near h~=3k/4.
        for d,r in critical_pairs(k):
            m=k+1+d
            q=(m+1)//2
            h=m-q
            assert x<=h<=5*x//4+1 and h<=k and q<=k
            assert q-r>=2
            row=rows[A+h]
            assert row and row[0]<=q<=row[1]
            center+=1
        if j in (3,5):
            direct_rows, direct_losses=direct_solver(k,C)
            assert direct_losses==loss
            assert all((set(range(q[0],q[1]+1)) if q else set())==direct_rows[n]
                       for n,q in enumerate(rows))
            direct+=1
    print('PASS j=',j,'A=',A,'sampled k=',5 if j==11 else R.k_high-R.k_low+1,flush=True)

# A family-2 example disproves the analogous third-loss equality.
_, loss=direct_solver(26,100)
assert [n for n in loss if n>0][:3]==[30,57,87]
result['negative_controls'].append({'A':30,'k':26,'losses':[30,57,87],
                                    'spacing_lower_bound':84})
# First three losses do not by themselves prove a full periodic template.
_, loss=direct_solver(10,60)
assert [n for n in loss if n>0][:4]==[14,25,36,47]
result['negative_controls'].append({'A':14,'k':10,'losses':[14,25,36,47],
                                    'note':'three early losses do not prove a period'})
result['counts']={'full_third_loss_windows':full,'empty_central_rows':gap,
                  'diagonal_strip_rows':stripe,'critical_third_witnesses':center,
                  'independent_full_set_checks':direct}
result['status']='PASS'
result['elapsed_seconds']=round(time.monotonic()-start,3)
(ROOT/'reports'/'third_family0_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
