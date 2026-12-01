#!/usr/bin/env python3
"""Run the overlay's reproducible tests and record real exit codes/times.

This does not replace the original repository's complete verification suite.
"""
from __future__ import annotations
import json
import subprocess
import sys
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
TESTS = [
    ('direct_B', ['tests/independent_b_audit.py']),
    ('hierarchy_endpoints', ['tests/independent_hierarchy_audit.py','--extended']),
    ('boundary_counterexamples', ['tests/independent_boundary_audit.py']),
    ('universal_recurrence', ['tests/independent_universal_audit.py']),
    ('automatic_sequences', ['tests/independent_automatic_audit.py']),
    ('endpoint_arithmetic', ['tests/check_endpoint_conjecture_arithmetic.py']),
    ('stratified_hierarchy', ['tests/independent_stratified_hierarchy_audit.py']),
    ('prior_art_overlap', ['tests/prior_art_overlap_audit.py']),
    ('upper_boundary_blocker', ['tests/upper_boundary_obstruction_audit.py']),
    ('certificate_auditor_selftest', ['tests/audit_certificate_metadata.py','--self-test']),
    ('phase5_integrity', ['tests/check_phase5_integrity.py']),
    ('full_cpp_replay_metadata_and_python_overlap', ['tests/audit_cpp_replay.py']),
]

def main():
    out=[]
    for name,args in TESTS:
        t=perf_counter()
        try:
            run=subprocess.run([sys.executable,*args],cwd=ROOT,text=True,
                               stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                               timeout=120)
            code=run.returncode
            info={'id':name,'code':code,'seconds':round(perf_counter()-t,3),
                  'stdout_tail':run.stdout.splitlines()[-3:],
                  'stderr_tail':run.stderr.splitlines()[-3:]}
        except subprocess.TimeoutExpired:
            info={'id':name,'code':124,'seconds':round(perf_counter()-t,3),'error':'120 s timeout'}
        out.append(info)
        print(('PASS' if info['code']==0 else 'FAIL'),name,info['seconds'],'s',flush=True)
        if info['code']:
            print(info,flush=True)
    result={'checks':len(out),'pass_count':sum(x['code']==0 for x in out),
            'source':'Independent overlay only; original complete repo suite not executed',
            'details':out}
    target=ROOT/'artifacts'/'phase5_independent_suite_report.json'
    target.write_text(json.dumps(result,indent=2)+'\n')
    print('WROTE',target,flush=True)
    if result['pass_count']!=result['checks']:
        raise SystemExit(1)

if __name__=='__main__':main()
