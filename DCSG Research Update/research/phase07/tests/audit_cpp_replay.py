#!/usr/bin/env python3
"""Check the complete independent C++ certificate replay file.

This checks the output's structure and compares an available Python
checkpoint. It does NOT recompute all game rows. The C++ generator does that.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from replay_full_hierarchy import targets

ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--file',type=Path,
        default=ROOT/'artifacts/full_hierarchy_cpp_certificates.jsonl')
    parser.add_argument('--python-file',type=Path,
        default=ROOT/'artifacts/full_hierarchy_replay.jsonl')
    parser.add_argument('--report',type=Path,
        default=ROOT/'artifacts/full_cpp_replay_audit.json')
    args=parser.parse_args()
    table=targets()
    records=[json.loads(s) for s in args.file.read_text().splitlines() if s.strip()]
    if len(records)!=len(table):
        raise SystemExit(f'FAIL record count: {len(records)} versus {len(table)}')
    for i,(entry, goal) in enumerate(zip(records,table)):
        j,kind,A,k=goal
        if entry['status']!='PASS' or (entry['index'],entry['j'],entry['kind'],entry['A'],entry['k'])!=(i,j,kind,A,k):
            raise SystemExit(f'FAIL parameter identity at index {i}')
        p=2*k+A+2
        if entry['p']!=p or not (0<=entry['t']<=2*p) or entry['bridge']!=entry['t']+k+p-1:
            raise SystemExit(f'FAIL metadata at index {i}')
    bykey={(rec['A'],rec['k']):rec for rec in records}
    if len(bykey)!=len(records):
        raise SystemExit('FAIL duplicate parameter')
    checked=0
    if args.python_file.exists():
        previous=[json.loads(s) for s in args.python_file.read_text().splitlines() if s.strip()]
        for rec in previous:
            row=bykey[(rec['A'],rec['k'])]
            if row['p']!=rec['p'] or row['t']!=rec['t'] or row['bridge']!=rec['bridge']:
                raise SystemExit(f'FAIL Python mismatch at {(rec["A"],rec["k"])}')
            checked+=1
    report={
        'status':'PASS',
        'scope':'All 10,323 fixed parameter certificates checked by independent C++ DP. '
                'Metadata audited here. Not a parameter-uniform symbolic theorem.',
        'cpp_records':len(records),
        'earlier_records':sum(r['j']<=11 for r in records),
        'j13_records':sum(r['j']==13 for r in records),
        'duplicate_count':0,
        'python_witness_matches':checked,
        'input_sha256':hashlib.sha256(args.file.read_bytes()).hexdigest(),
        'compiler':'C++17, g++ -O3',
    }
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(report,indent=2)+'\n')
    print('PASS',json.dumps(report,sort_keys=True))

if __name__=='__main__': main()
