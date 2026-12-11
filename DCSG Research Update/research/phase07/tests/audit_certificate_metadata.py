#!/usr/bin/env python3
"""Check ALL published hierarchy CSV metadata without rerunning game DP.

From the complete original repository root, run:
    python tests/audit_certificate_metadata.py
From the standalone overlay, use:
    python tests/audit_certificate_metadata.py --self-test

A passing metadata audit does NOT verify the rows reported in a certificate.
To check the actual game recurrence, run the independent solvers separately.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


import argparse
import csv
import hashlib
import io
import json
from pathlib import Path


def csv_records(text: str):
    return [{name: int(value) for name,value in record.items()}
            for record in csv.DictReader(io.StringIO(text))]


def audit(old: list[dict], new: list[dict], old_summary: dict, new_summary: dict,
          enforce_full: bool = True):
    expected = set()
    for A, data in old_summary['regimes'].items():
        for k in range(data['k_min'], data['k_max']+1):
            expected.add((int(A), k))
    for data in new_summary['regimes']:
        for k in range(data['k_min'], data['k_max']+1):
            expected.add((data['A'],k))

    seen = set()
    for r in [*old,*new]:
        key = (r['A'],r['k'])
        assert key in expected, ('unexpected parameter',key)
        assert key not in seen, ('duplicate parameter',key)
        seen.add(key)
        assert r['period'] == 2*r['k'] + r['A'] + 2, ('period',key)
        assert r['bridge'] == r['window_start'] + r['k'] + r['period']-1, ('bridge',key)
        assert r['max_n_checked'] >= r['bridge'], ('short horizon',key)
        assert 0 <= r['window_start'] <= 2*r['period'], ('window range',key)
        assert r['least_start_period'] == (r['A'] if r['k']==r['A']-1 else r['period']), ('minimality field',key)
        if 'group_j' in r:
            j,position = r['group_j'],r['position']
            assert j >= 3 and j % 2 == 1 and position in (0,1)
            expected_A = (2+(5 if position==0 else 8)*(1<<j))//3
            assert r['A']==expected_A, ('family formula',key)
    assert expected == seen, ('missing parameter pairs',len(expected-seen))
    if enforce_full:
        assert len(old)==old_summary['certificates']==2583
        assert len(new)==new_summary['certificates']==7740
        assert len(seen)==10323
    return {'earlier':len(old),'j13':len(new),'all':len(seen),
            'distinct_intervals':len(old_summary['regimes'])+len(new_summary['regimes']),
            'failures':0}


def check_repo(root: Path):
    base = root/'data'/'certificates'
    names=['regime_hierarchy_certificates.csv', 'regime_hierarchy_j13.csv']
    sums=['regime_hierarchy_summary.json','regime_hierarchy_j13_summary.json']
    for name in [*names,*sums]:
        if not (base/name).is_file():
            raise FileNotFoundError(f'Missing {base/name}. Install overlay into the original repository; do not infer or invent source data.')
    old_summary,new_summary=[json.loads((base/name).read_text()) for name in sums]
    for filename,meta in zip(names,[old_summary,new_summary]):
        actual=hashlib.sha256((base/filename).read_bytes()).hexdigest()
        assert actual==meta['certificate_csv_sha256'], ('SHA-256 mismatch',filename)
    old,new=[csv_records((base/name).read_text()) for name in names]
    return audit(old,new,old_summary,new_summary)


def check_self_test():
    rows = [
        dict(k=58,A=86,period=204,window_start=58,bridge=319,
             least_start_period=204,max_n_checked=1000,group_j=5,position=1),
        dict(k=59,A=86,period=206,window_start=59,bridge=323,
             least_start_period=206,max_n_checked=1000,group_j=5,position=1),
    ]
    old_summary={'regimes':{'86':{'k_min':58,'k_max':59}}}
    new_summary={'regimes':[]}
    out = audit(rows,[],old_summary,new_summary,enforce_full=False)
    assert out['all']==2
    for change in (lambda r: r.update(period=999),
                   lambda r: r.update(bridge=0)):
        wrong=[dict(r) for r in rows]
        change(wrong[0])
        try:
            audit(wrong,[],old_summary,new_summary,enforce_full=False)
        except AssertionError:
            pass
        else:
            raise AssertionError('Checker did not detect a known invalid field')
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--self-test',action='store_true')
    p.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    data = check_self_test() if a.self_test else check_repo(a.repo_root)
    print('PASS:',json.dumps(data,sort_keys=True))
    print('Scope: published CSV fields and hashes only. This is NOT game-state recertification.')

if __name__=='__main__':
    main()
