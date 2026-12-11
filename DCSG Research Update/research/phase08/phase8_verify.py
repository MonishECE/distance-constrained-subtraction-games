#!/usr/bin/env python3
"""Phase 8: verify fixed k, conjectural boundary evidence, and first-heap theorem.

Uses only local source programs. It does not read the published certificate tables.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def run(cmd):
    r=subprocess.run([str(c) for c in cmd],capture_output=True,text=True)
    if r.returncode:
        raise AssertionError(f"command failed: {cmd}\n{r.stdout}\n{r.stderr}")
    return r.stdout

def K(j):
    x=11*(1<<(j+1))
    return {1:(x+1)//9,3:(x-5)//9,5:(x+7)//9}[j%6]

def param(j):
    u=(2+8*(1<<(j-2)))//3
    A=4*u-2
    return u,A

def parse_sets(text):
    def get(pattern):
        m=re.search(pattern,text)
        assert m,(pattern,text)
        return m
    small=[int(x) for x in get(r'smallA=\{([^}]*)\}').group(1).split(',') if x]
    mid=[int(x) for x in get(r'midA=\{([^}]*)\}').group(1).split(',') if x]
    mismatch=int(get(r'first_template_mismatch=(-?\d+)').group(1))
    C=int(get(r'\bC=(\d+)').group(1))
    near={int(d):(int(lo),int(hi)) for d,lo,hi in re.findall(r'(?<!\d)(\d+):\[(-?\d+),(-?\d+)\]',text)}
    return dict(small=sorted(small),mid=sorted(mid),mismatch=mismatch,C=C,near=near)

def main():
    for name in ('stream_probe','certify_window','endpoint_probe'):
        run(['g++','-O3','-std=c++17','-Wall','-Wextra','-pedantic',str(ROOT/(name+'.cpp')),'-o',str(ROOT/name)])
    smalltest=run([sys.executable,str(ROOT/'test_first_restricted_heap.py')])
    record=[]
    for j in range(7,26,2):
        u,A=param(j)
        end=K(j)
        assert end<A-1 and u%3 in (0,1,2)
        h=A//2
        q=(7*u)//3
        E=sorted(set([q,(7*u+2)//3]))
        C=10*u-6
        for k in (end,end+1):
            out=run([str(ROOT/'stream_probe'),j,k]);parsed=parse_sets(out)
            p=2*k+A+2; N=p+A
            assert parsed['C']==C
            assert parsed['small']==([u] if k==end else sorted([u,*E])),(j,k,parsed)
            assert parsed['mid']==sorted([u-1,h] if k==end else [h]),(j,k,parsed)
            assert parsed['mismatch']==(-1 if k==end else N),(j,k,parsed)
            if k==end+1:
                if u%3==0: start=q-4; limit=2
                elif u%3==1: start=q-5; limit=6
                else: start=q-4; limit=6
                for d in range(7):
                    want=(start+d,start+d+2) if d<=limit else (0,0)
                    assert parsed['near'][d]==want,(j,k,d,parsed['near'][d],want)
                # Independent full-array implementation for eight moderate groups.
                if j<=21:
                    old=run([str(ROOT/'endpoint_probe'),j,k]);oldp=parse_sets(old)
                    assert oldp==parsed,(j,k,'ring/full array mismatch')
            record.append({'j':j,'k':k,'A':A,'u':u,'p':p,'N':N,
                           'first_mismatch':parsed['mismatch'],
                           'P_reaching_at_p_plus_u':parsed['small'],
                           'P_reaching_at_p_plus_h':parsed['mid'],
                           'evidence':'finite exact recurrence, not all-parameter proof'})
    # Exact finite repeated-state windows + induction bridges, not prefix-only scans.
    j=25
    u,A=param(j)
    low=(11*(1<<(j-1))-2)//3
    high=K(j)
    certified=[]
    for k,t in [(low,low),(high,0)]:
        out=run([str(ROOT/'certify_window'),j,k,t])
        assert 'status=PROVED_FIXED_K' in out
        certified.append(dict(k=k,t=t,output=out.strip()))
    # Independent universal recurrence proves the lower neighbor failure.
    from test_first_restricted_heap import universal_alive
    t=low//2
    assert universal_alive(t)==0
    report={'version':'phase8-2026-11-19',
            'first_heap_test_output':smalltest.strip(),
            'boundary_groups_tested':[r['j'] for r in record if r['k']==K(r['j'])+1],
            'finite_boundary_records':record,
            'new_j25_endpoints_certified':certified,
            'new_j25_lower_neighbor':{'k':low-1,'first_counterexample_n':low,'universal_r_at_n_over_2':0},
            'conjectural_infinite_parameter_endpoint':True,
            'uniform_theorem_proved':False,
            'all_interior_j25_cases_certified':False}
    (ROOT/'phase8_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS: first restricted heap, 20 boundary probes, 8 independent ring/full array comparisons')
    print('PASS: exact k-row fixed-parameter certificates for both j=25 endpoints')
    print('PASS: lower-adjacent counterexample using the universal recurrence')
    print('OPEN: parameter-uniform upper-endpoint theorem and j=25 interval interior')

if __name__=='__main__':main()
