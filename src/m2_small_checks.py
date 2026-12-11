#!/usr/bin/env python3
"""Reproduce the stored m=2 scan and seek exact fixed-k period witnesses."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
sys.path.insert(0, str(ROOT / 'methodology/theorem_B'))
from fast_solver import fast_interval_solver
from verify_hierarchy import find_window
from verify_theorems_ab import interval_solver, naive_solver

SOURCE = ROOT / 'data/comparison/m0_m1_m2_k2_15_n10000_scan_results.csv'


def residues(text):
    return {int(value) for value in text.strip('{}').split(',') if value}


def check_record(row):
    k = int(row['k'])
    m = int(row['m'])
    p = int(row['period'])
    pre = int(row['preperiod'])
    limit = int(row['n_max'])
    expected_residues = residues(row['p_residues'])
    rows, starts = fast_interval_solver(k, m, limit)
    mismatches = [n for n in range(limit-p+1) if starts[n] != starts[n+p]]
    observed_pre = mismatches[-1] + 1 if mismatches else 0
    if observed_pre != pre:
        raise RuntimeError(f'Preperiod mismatch at k={k}: {observed_pre} != {pre}')
    for n in range(pre, limit+1):
        if starts[n] != (n % p in expected_residues):
            raise RuntimeError(f'Stored residue mismatch at k={k}, n={n}')
    witness = None
    for multiple in range(1, 5):
        t = find_window(rows, k, multiple*p)
        if t is not None:
            witness = (multiple, t)
            break
    record = {'m': m, 'k': k, 'scan_n_max': limit, 'period': p,
              'scan_preperiod': pre, 'residues': sorted(expected_residues),
              'scan_reproduced': True}
    if witness is None:
        record.update(status='COMPUTATIONAL_SUPPORT_ONLY', fixed_k_certificate=False,
                      full_state_window_search_through_start_period_multiple=4)
        return record
    multiple, t = witness
    full_state_period = multiple*p
    bridge = max(pre, t+k) + full_state_period - 1
    if bridge > limit:
        raise RuntimeError(f'Insufficient bridge horizon at k={k}: {bridge}>{limit}')
    for n in range(pre, bridge+1):
        if starts[n] != (n % p in expected_residues):
            raise RuntimeError(f'Bridge mismatch at k={k}, n={n}')
    reference = interval_solver(k, m, bridge)
    direct = naive_solver(k, m, bridge)
    if (rows[:bridge+1], starts[:bridge+1]) != reference or reference != direct:
        raise RuntimeError(f'Independent solver mismatch at k={k}')
    record.update(status='FIXED_K_CERTIFICATE_PLUS_INDUCTION', fixed_k_certificate=True,
                  window_start=t, full_state_period=full_state_period,
                  bridge_through_inclusive=bridge,
                  independent_solvers=('interval', 'direct_boolean', 'event'))
    return record


def run(source=SOURCE):
    with source.open(newline='', encoding='utf-8') as handle:
        rows = [row for row in csv.DictReader(handle) if row['m'] == '2']
    if len(rows) != 14:
        raise RuntimeError(f'Expected 14 m=2 records, found {len(rows)}')
    records = [check_record(row) for row in rows]
    return {
        'scope': 'Fourteen stored m=2 scans reproduced through n=10000; '
                 'repeated-window cases have fixed-k induction certificates. '
                 'No parameter-uniform m=2 theorem is claimed.',
        'source': (source.relative_to(ROOT).as_posix() if source.is_relative_to(ROOT)
                   else str(source)),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'scan_records_reproduced': len(records),
        'fixed_k_certificates': sum(row['fixed_k_certificate'] for row in records),
        'records': records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=SOURCE)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    report = run(args.source.resolve())
    text = json.dumps(report, indent=2) + '\n'
    if args.out:
        args.out.write_text(text, encoding='utf-8')
    print(json.dumps({key: value for key, value in report.items() if key != 'records'}, indent=2))


if __name__ == '__main__':
    main()
