#!/usr/bin/env python3
"""Independent checks of the universal run hierarchy and symbolic identities.

The finite checks test implementations. The algebraic equalities hold as formal
identities in the indeterminate x=2**j (represented by exact rational pairs).
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import json
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class Linear:
    def __init__(self,a=0,b=0):
        self.a,self.b=F(a),F(b)
    def __add__(self,other):
        if not isinstance(other,Linear): other=Linear(0,other)
        return Linear(self.a+other.a,self.b+other.b)
    def __neg__(self): return Linear(-self.a,-self.b)
    def __sub__(self,other): return self + (-other if isinstance(other,Linear) else -Linear(0,other))
    def __mul__(self,k): return Linear(self.a*k,self.b*k)
    def __rmul__(self,k): return self*k
    def __eq__(self,other):
        if not isinstance(other,Linear): other=Linear(0,other)
        return (self.a,self.b)==(other.a,other.b)
    def __repr__(self): return f'({self.a})*x+({self.b})'

# x = 2**j, j odd >=3. All identities below are exact over Q[x].
G0=Linear(F(5,3),F(2,3))
L0=Linear(F(1,6),F(-1,3))
G1=Linear(F(8,3),F(2,3))
L1=Linear(F(2,3),F(-1,3))
G2=Linear(F(11,3),F(2,3))
L2=Linear(F(5,3),F(-1,3))
G0_next=Linear(F(20,3),F(2,3))
L0_next=Linear(F(2,3),F(-1,3))
G1_next=Linear(F(32,3),F(2,3))
L1_next=Linear(F(8,3),F(-1,3))

IDENTITIES={
    'gap_0_maps_to_run_2_start': (2*(G0+L0),G2),
    'gap_1_maps_to_next_group_0_start': (2*(G1+L1),G0_next),
    'gap_2_maps_to_next_group_1_start': (2*(G2+L2),G1_next),
    'gap_0_maps_to_run_2_length': (2*(G1-G0-L0)-1,L2),
    'gap_1_maps_to_next_group_0_length': (2*(G2-G1-L1)-1,L0_next),
    'gap_2_maps_to_next_group_1_length': (2*(G0_next-G2-L2)-1,L1_next),
}
for name,(lhs,rhs) in IDENTITIES.items():
    assert lhs==rhs,(name,lhs,rhs)


def run_formula(j,e):
    x=1<<j
    G=((2+5*x)//3,(2+8*x)//3,(2+11*x)//3)[e]
    L=(((x//2)-1)//3, ((2*x)-1)//3, ((5*x)-1)//3)[e]
    assert L>0
    return G,G+L-1

# Independently compute full game P-state rows for the finite base.
def direct_universal_prefix(limit=50,k=64,m=1):
    positions=[[False]*(k+1) for _ in range(limit+1)]
    for s in range(1,k+1): positions[0][s]=True
    r=[1]
    for n in range(1,limit+1):
        for s in range(1,k+1):
            positions[n][s]=not any(
                positions[n-move][move]
                for move in range(1,min(k,n)+1)
                if abs(move-s)>m
            )
        r.append(int(any(positions[n][1:])))
    return r

prefix=direct_universal_prefix()
assert prefix[:14] == [1,1,1,1,1,0,1,0,1,1,1,0,0,0],prefix[:14]

LIMIT=2_000_000
r=bytearray(LIMIT+1)
r[:10]=bytes(prefix[:10])
for n in range(10,LIMIT+1):
    q=n>>1
    r[n]=1-(max(r[q],r[q+1]) if (n&1) else r[q])
assert bytes(r[:51])==bytes(prefix)

observed=[]
start=None
for n in range(LIMIT+1):
    if r[n] and start is None: start=n
    if not r[n] and start is not None:
        observed.append((start,n-1)); start=None
# Ignore the last run if it touches the truncated horizon.
expected=[(0,4),(6,6),(8,10)]
for j in range(3,50,2):
    for e in (0,1,2):
        lo,hi=run_formula(j,e)
        if hi < LIMIT: expected.append((lo,hi))
assert observed==expected,(observed,expected)
assert any(lo>=500_000 for lo,hi in expected)

report={
    'status':'PASS', 'exact_symbolic_identities':list(IDENTITIES),
    'direct_game_prefix_through':50,
    'recurrence_checked_through':LIMIT,
    'completed_maximal_one_runs_matched':len(expected),
    'last_complete_run':expected[-1],
    'proof_scope':'Finite audits and polynomial identities support a separate infinite induction proof. Not a new independent-literature originality claim.'
}
art=ROOT/'artifacts'/'phase6'/'run_hierarchy_proof_check.json'
art.parent.mkdir(parents=True,exist_ok=True)
art.write_text(json.dumps(report,indent=2)+'\n')
print('PASS:',len(IDENTITIES),'symbolic identities; first',LIMIT,'sequence values;',len(expected),'complete 1-runs')
