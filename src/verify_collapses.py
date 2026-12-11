#!/usr/bin/env python3
"""Certify the eight separate arithmetic-collapse cases and their upper bounds."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from verify_hierarchy import COLLAPSE_ONLY, certify, falsify
from verify_j13 import COLLAPSE


def run():
    records = []
    for A, k in [*COLLAPSE_ONLY, COLLAPSE]:
        certificate = certify(k, A)
        if certificate['least_start_period'] != A:
            raise RuntimeError(f'Least-period collapse failed at A={A}')
        if falsify(A, A) != A:
            raise RuntimeError(f'Immediate upper boundary failed at A={A}')
        certificate['upper_failure'] = {'k': A, 'first_n': A}
        records.append(certificate)
    return {'scope': 'Eight separate fixed-k collapse certificates plus induction; '
                     'not included in the 10323 interval-pair count.',
            'certificates': len(records), 'records': records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    report = run()
    if len(report['records']) != 8:
        raise RuntimeError('Expected eight collapse certificates')
    text = json.dumps(report, indent=2) + '\n'
    if args.out:
        args.out.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()
