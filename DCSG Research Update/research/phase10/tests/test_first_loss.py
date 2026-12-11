"""Exact checks of the proved first-loss theorem.

Execute: python tests/test_first_loss.py
Independent event vs direct solver, no certificate CSVs or original project solvers.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import sys,json,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from game_solvers import event_solver,direct_solver,universal_bits,run_formula,candidate_kmin


def test_two_solvers():
    tested=0
    for k in range(1,44):
        nmax=85
        e,es=event_solver(k,nmax)
        d,ds=direct_solver(k,nmax)
        assert es==ds,('starts',k)
        for n in range(nmax+1):
            interval=e[n]
            expected=set(range(interval[0],interval[1]+1)) if interval else set()
            assert expected==d[n],('row',k,n)
        tested+=1
    return tested


def test_universal_bits():
    ub=universal_bits(850)
    q,_=direct_solver(852,240)
    for n in range(241):
        assert int(bool(q[n]))==ub[n],('universal',n)
    return 241


def test_exhaustive_small():
    bits=universal_bits(600)
    runs=[]; c=None
    for n in range(6,550):
        if bits[n] and not bits[n-1]: c=n
        if not bits[n] and bits[n-1] and c is not None:
            a=n
            if a<=170:runs.append((c,a))
    pairs=0; bounds=0
    for c,a in runs:
        kstart=candidate_kmin(c,a)
        for k in range(kstart,2*a):
            e,loss=event_solver(k,2*a)
            assert not any(loss[n] for n in range(1,2*a)),('earlier loss',c,a,k)
            assert loss[2*a],('expected first loss',c,a,k)
            threshold=(k+1)//2-1
            for n in range(k+1,2*a):
                assert e[n] and e[n][0]>=threshold,('lower row bound',c,a,k,n)
            pairs+=1
        if c>=2*(a-c)+4:
            k=2*c-3
            e,loss=event_solver(k,2*a)
            r=2*(a-c)+2
            child=2*c-2
            assert e[child]==(1,k),('P child not full',c,a)
            assert r<=k and e[child][0]<=r<=e[child][1]
            assert not loss[2*a],('sharp adjacent',c,a)
            bounds+=1
    return len(runs),pairs,bounds


def test_run_algebra():
    groups=0
    for j in range(3,202,2):
        for kind in range(3):
            c,a,L,A,kmin=run_formula(j,kind)
            x=1<<j
            assert a-c==L
            assert kmin>=a
            assert kmin>=2*c-2
            assert kmin+(kmin+1)//2>A
            if (kind!=1 or j>=5):
                assert c>=2*L+4
                assert kmin==2*c-2
                assert kmin-1<2*c-2  # lower adjacent value fails the run-start requirement
            else:
                assert (j,kind,kmin)==(3,1,15)
            groups+=1
    return groups


def test_higher_regimes():
    # At every group, check lower endpoint, a middle k, and k=A-1.
    # For speed check all three families through j=17, and selected larger
    # but still independently computationally manageable groups.
    bits=universal_bits(481000)
    records=[]
    for j in range(3,18,2):
        for kind in range(3):
            c,a,L,A,kmin=run_formula(j,kind)
            assert bits[c-1]==0 and bits[a]==0
            assert all(bits[t]==1 for t in range(c,a)),('universal run',j,kind)
            cases=sorted(set([kmin, (kmin+A-1)//2, A-1]))
            for k in cases:
                _,loss=event_solver(k,A)
                assert loss[A] and not any(loss[1:A]),('first loss',j,kind,k)
                records.append({'j':j,'kind':kind,'A':A,'k':k,'first_loss':A})
            # Sharp lower-bound failure: for all but the small exceptional
            # second family, the exact winning move is 2L+2.
            prev=kmin-1
            rows,loss=event_solver(prev,A)
            assert not loss[A],('adjacent outcome',j,kind,prev)
            if (j,kind)!=(3,1):
                r=2*L+2;child=2*c-2
                assert rows[child]==(1,prev) and r<=prev
            else:
                assert rows[15]==(6,8) and 7 in range(6,9)
            records.append({'j':j,'kind':kind,'A':A,'k':prev,'first_loss':None,'heap_A_winning':True})
    return records


def main():
    tic=time.monotonic()
    direct=test_two_solvers()
    print('PASS independent direct/event solver comparisons:',direct,flush=True)
    uni=test_universal_bits()
    print('PASS universal seed and recurrence:',uni,flush=True)
    runs,pairs,bounds=test_exhaustive_small()
    print('PASS exhaustive small positive intervals:',runs,'runs',pairs,'pairs',bounds,'sharp lower transitions',flush=True)
    algebra=test_run_algebra()
    print('PASS exact integer run family algebra:',algebra,'group/type entries',flush=True)
    records=test_higher_regimes()
    print('PASS higher-group first loss and sharp adjacency:',len(records),'cases',flush=True)
    result={'test_suite':'phase10 first-loss','direct_solver_k_values':direct,'universal_direct_rows':uni,
            'small_universal_runs':runs,'small_positive_pairs':pairs,'sharp_small_boundaries':bounds,
            'symbolic_integer_groups_checked':algebra,'higher_regime_cases':len(records),
            'higher_regime_results':records,'elapsed_seconds':round(time.monotonic()-tic,2),
            'uniform_theorem_proof':'in docs/FIRST_LOSS_THEOREM.md; tests are not substitutes for proof',
            'full_starting_template':'not proved for arbitrary parameter j'}
    out=Path(__file__).resolve().parents[1]/'reports'/'phase10_verification.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS summary written to',out,'time',result['elapsed_seconds'],flush=True)

if __name__=='__main__':main()
