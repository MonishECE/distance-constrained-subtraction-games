"""Executable independent audit. Run: python tests/test_second_loss.py"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import sys,json,time,random
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from second_loss import (regime,critical_pairs,check_witness,universal_one,
                         direct_solver,event_solver,second_positive_loss)

start=time.monotonic()
report={"phase":"11","status":"running","symbolic_theorems":[
    "second loss for all family 0 odd j>=3 at full first-loss k interval",
    "second loss for all family 2 odd j>=3 at full first-loss k interval",
    "second loss for family 1 odd j>=5 at stated lower subinterval"],
    "counts":{},"small_counterexamples":[]}

# Very small states: two algorithms with different internal representations.
direct_pairs=0
for k in range(1,48):
    nmax=150
    rows_d,lose_d=direct_solver(k,nmax)
    rows_e,lose_e=event_solver(k,nmax)
    assert lose_d==lose_e,(k,"loss mismatch")
    for n,row in enumerate(rows_e):
        assert (set(range(row[0],row[1]+1)) if row else set()) == rows_d[n],(k,n)
    direct_pairs+=1
report['counts']['small_solver_crosschecks_k']=direct_pairs

# All k in small to moderate complete parameter groups, without certificate data.
completed=0
for j in (3,5,7,9):
    for f in (0,2) if j==3 else (0,1,2):
        R=regime(j,f)
        for k in range(R.k_low,R.k_high+1):
            for d,r in critical_pairs(k):
                q,v=check_witness(R,k,d,r)
            _,losses=event_solver(k,R.A+k+1)
            positive=[n for n in losses if n>0]
            assert positive==[R.A,R.A+k+1],(j,f,k,positive[:5])
            completed+=1
report['counts']['complete_parameter_solver_checks']=completed

# Check every critical witness for six groups (larger ranges, no full game solver).
params=0; checks=0
for j in (3,5,7,9,11,13):
    for f in (0,2) if j==3 else (0,1,2):
        R=regime(j,f)
        for k in range(R.k_low,R.k_high+1):
            params+=1
            for d,r in critical_pairs(k):
                check_witness(R,k,d,r)
                checks+=1
report['counts']['exact_midpoint_parameters_through_j13']=params
report['counts']['exact_midpoint_witnesses_through_j13']=checks

# Far beyond practical finite-game simulation: test arithmetic and recurrence
# at endpoints, midpoint, and a deterministic random sample in each group.
rng=random.Random(110011)
huge_checks=0
for j in range(3,202,2):
    for f in (0,2) if j==3 else (0,1,2):
        R=regime(j,f)
        ks={R.k_low,R.k_low+1,(R.k_low+R.k_high)//2,R.k_high-1,R.k_high}
        for _ in range(3): ks.add(rng.randrange(R.k_low,R.k_high+1))
        for k in ks:
            if not R.k_low <=k<=R.k_high:continue
            for d,r in critical_pairs(k):
                check_witness(R,k,d,r)
                huge_checks+=1
report['counts']['large_index_midpoint_checks_through_j201']=huge_checks

# Explain why this theorem cannot extend to the entire third family's first-loss range.
negative=[]
for A,k,n in ((22,16,39),(22,18,41),(86,80,167),(86,82,169)):
    rows,lost=direct_solver(k,n)
    assert A in lost and n not in lost, (A,k,n)
    reaching=[r for r in range(1,min(k,n)+1) if r in rows[n-r]]
    assert reaching
    negative.append({"A":A,"k":k,"candidate_heap":n,
                     "result":"winning","winning_first_removal":reaching[0]})
report['small_counterexamples']=negative

# A=22 complete finite classification, with two independent implementations.
second_table=[]
for k in range(15,22):
    rows_d,lose_d=direct_solver(k,135)
    rows_e,lose_e=event_solver(k,135)
    assert lose_d==lose_e
    positives=[n for n in lose_d if n>0]
    assert positives[0]==22
    second_table.append({"k":k,"first":22,"second":positives[1],
                         "at_A_plus_k_plus_1":positives[1]==22+k+1})
report['A22_complete_finite_classification']=second_table

# Third-loss spacing: the general lower bound is symbolic. Equality in family 0
# is an OPEN conjecture. Record the finite scan, not a proof of the infinite law.
third_scanned=0
for j in (3,5,7,9):
    R=regime(j,0)
    for k in range(R.k_low,R.k_high+1):
        target=R.A+2*k+2
        _,lost=event_solver(k,target)
        positive=[n for n in lost if n>0]
        assert positive == [R.A,R.A+k+1,target],(j,k,positive[:4])
        third_scanned+=1
report['counts']['family0_third_loss_conjecture_finite_checks']=third_scanned

# The analogous proposed equality is not true in the full family-2 interval.
_,fam2_losses=direct_solver(26,100)
assert [x for x in fam2_losses if x>0][:3]==[30,57,87]
# Three correct early losses do not by themselves prove a period.
_,fam0_losses=direct_solver(10,80)
assert [x for x in fam0_losses if x>0][:4]==[14,25,36,47]

# Simple A=14 hand-witness report.
small=[]
for k in range(10,14):
    R=regime(3,0)
    for d,r in critical_pairs(k):
        q,v=check_witness(R,k,d,r)
        assert v in (9,10) and q in (9,10,11)
        small.append({"k":k,"d":d,"first_removal":r,
                      "winning_reply":q,"reply_leaves_heap":v,
                      "first_loss":R.A,"second_loss":R.A+k+1})
report['A14_hand_witnesses']=small

report['status']='PASS'
report['elapsed_seconds']=round(time.monotonic()-start,3)
(ROOT/'reports'/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'PASS','counts':report['counts'],
                  'A22':second_table,'elapsed_seconds':report['elapsed_seconds']},indent=2))
