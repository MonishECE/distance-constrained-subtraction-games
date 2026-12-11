#!/usr/bin/env python3
"""Validate algebra of the candidate upper-endpoint formula, not game truth."""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]


def values(j):
    assert j>=7 and j%2
    x=1 << (j+1)
    delta={1:5,3:11,5:-1}[j%6]
    eps={1:1,3:-5,5:7}[j%6]
    assert (x+delta)%9==0
    assert (11*x+eps)%9==0
    A=(2+8*(1<<j))//3
    d=(x+delta)//9
    K=(11*x+eps)//9
    assert A-d==K
    lower=(11*(1<<(j-1))-2)//3
    assert 1<=lower<=K<A
    return A,d,K,lower

record=[]
for j in range(7,202,2):
    A,d,K,low=values(j)
    if j+2<202:
        A2,d2,K2,low2=values(j+2)
        c={1:-1,3:-5,5:1}[j%6]
        assert A2==4*A-2
        assert d2==4*d+c
        assert K2==4*K-2-c
    if j<=23:record.append({'j':j,'A':A,'d_candidate':d,'K_candidate':K,'lower_candidate':low})
path=ROOT/'artifacts'/'phase6'/'endpoint_algebra_check.json';path.parent.mkdir(parents=True,exist_ok=True)
path.write_text(json.dumps({'status':'PASS','tested_odd_j_count':98,'statement':'Candidate integer identities only. Game endpoint theorem OPEN.','examples':record},indent=2)+'\n')
print('PASS: candidate endpoint integrality and two-step identities for 98 odd indices; no game theorem claimed')
