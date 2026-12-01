#!/usr/bin/env python3
"""Run independent Phase5/Phase6 checks; record failures, no silent skips."""
from __future__ import annotations
import json,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TESTS=[
    ['tests/run_independent_suite.py'],
    ['tests/verify_run_hierarchy_proof.py'],
    ['tests/verify_prior_art_parameter_convention.py'],
    ['tests/verify_endpoint_candidate_algebra.py'],
    ['tests/classify_immediate_periodicity.py'],
]
report=[]
for args in TESTS:
    begin=time.perf_counter()
    p=subprocess.run([sys.executable,*args],cwd=ROOT,text=True,capture_output=True,timeout=180)
    record={'script':args[0],'status':'PASS' if p.returncode==0 else 'FAIL',
            'returncode':p.returncode,'seconds':round(time.perf_counter()-begin,2),
            'stdout_tail':p.stdout.splitlines()[-6:],
            'stderr_tail':p.stderr.splitlines()[-6:]}
    report.append(record)
    print(record['status'],args[0],record['seconds'],'s',flush=True)
    if p.returncode:
        print('ERROR',record,flush=True)
result={'status':'PASS' if all(r['returncode']==0 for r in report) else 'FAIL',
        'check_groups':len(report),'passed_groups':sum(r['returncode']==0 for r in report),
        'independent_phase5_subtests':12,
        'new_phase6_subtests':4,
        'original_complete_repository_tests_run':False,
        'original_integrated_manuscript_compiled':False,
        'scope':'Local overlay plus saved exact certificate witnesses; not a general upper-endpoint proof',
        'details':report}
out=ROOT/'artifacts/phase6/phase6_suite_report.json';out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,indent=2)+'\n')
print('REPORT',out)
if result['status']!='PASS':raise SystemExit(1)
