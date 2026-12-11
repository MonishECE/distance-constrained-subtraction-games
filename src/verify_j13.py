#!/usr/bin/env python3
"""Certify the j=13 extension of the regime hierarchy.

Two second-position regimes are added:
    A=13654 (first 1-run of group 13), k=10922..13653
    A=21846 (second 1-run of group 13), k=15018..20025
plus the collapse-only A=30038 at k=30037.

Records are appended to a JSONL checkpoint so an interrupted run resumes.
Usage: python src/verify_j13.py [A]
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence_manifest import loads_json_strict

sys.path.insert(0, 'src')
from verify_hierarchy import certify, falsify

REGIMES = [(13654, 10922, 13653), (21846, 15018, 20025)]
EXPECTED_PARAMS = {(A, k) for A, lo, hi in REGIMES for k in range(lo, hi + 1)}
COLLAPSE = (30038, 30037)
BASE = Path('data/certificates')
CHECKPOINT = BASE / 'regime_hierarchy_j13_records.jsonl'


def load_done():
    done = {}
    if CHECKPOINT.exists():
        data = CHECKPOINT.read_bytes()
        if data and not data.endswith(b'\n'):
            last_break = data.rfind(b'\n')
            tail = data[last_break + 1:]
            try:
                loads_json_strict(tail)
            except (json.JSONDecodeError, UnicodeDecodeError):
                data = data[:last_break + 1]
            else:
                data += b'\n'
            CHECKPOINT.write_bytes(data)
        for line_number, line in enumerate(data.decode('utf-8').splitlines(), 1):
            if not line.strip():
                continue
            rec = loads_json_strict(line)
            expected_keys = {'k', 'A', 'period', 'window_start', 'bridge',
                             'least_start_period', 'max_n_checked'}
            if set(rec) != expected_keys or not all(type(value) is int for value in rec.values()):
                raise ValueError(f'Invalid checkpoint record at line {line_number}')
            A, k, p, t = (rec[key] for key in ('A', 'k', 'period', 'window_start'))
            if ((A, k) not in EXPECTED_PARAMS or
                    p != 2 * k + A + 2 or not 0 <= t <= 2 * p or
                    rec['bridge'] != t + k + p - 1 or
                    rec['max_n_checked'] < rec['bridge'] or
                    rec['least_start_period'] != (A if k == A - 1 else p)):
                raise ValueError(f'Inconsistent checkpoint record at line {line_number}')
            if (A, k) in done:
                raise ValueError(f'Duplicate checkpoint record at line {line_number}')
            done[(A, k)] = rec
    return done


def validate_against_published(done, freshly_certified, out_csv):
    """Prevent a reused checkpoint from silently replacing published evidence."""
    if not out_csv.exists():
        if set(done) != freshly_certified:
            raise RuntimeError('Cached j=13 records require the published CSV; '
                               'remove the checkpoint to recertify from scratch')
        return 0
    summary_path = out_csv.with_name('regime_hierarchy_j13_summary.json')
    summary = loads_json_strict(summary_path.read_text(encoding='utf-8'))
    if hashlib.sha256(out_csv.read_bytes()).hexdigest() != summary['certificate_csv_sha256']:
        raise RuntimeError('Published j=13 CSV does not match its recorded SHA-256')
    with out_csv.open(newline='', encoding='utf-8') as handle:
        rows = [{key: int(value) for key, value in row.items()}
                for row in csv.DictReader(handle)]
    published = {}
    for row in rows:
        key = (row['A'], row['k'])
        if key in published:
            raise RuntimeError(f'Duplicate published j=13 record: {key}')
        published[key] = row
    if published != done:
        raise RuntimeError('New or cached j=13 records do not match published evidence; '
                           'review the difference instead of overwriting it')
    return len(done) - len(freshly_certified)


def main():
    BASE.mkdir(parents=True, exist_ok=True)
    only = int(sys.argv[1]) if len(sys.argv) > 1 else None
    done = load_done()
    freshly_certified = set()
    with CHECKPOINT.open('a', encoding='utf-8') as f:
        for A, lo, hi in REGIMES:
            if only is not None and A != only:
                continue
            print(f'=== A={A} k={lo}..{hi} ===', flush=True)
            for k in range(lo, hi + 1):
                if (A, k) in done:
                    continue
                rec = certify(k, A)
                f.write(json.dumps(rec) + '\n')
                f.flush()
                done[(A, k)] = rec
                freshly_certified.add((A, k))
                if (k - lo) % 200 == 0:
                    print(f'  k={k} ({k - lo + 1}/{hi - lo + 1})', flush=True)
    print('checkpoint records:', len(done), flush=True)

    all_done = all((A, k) in done for A, lo, hi in REGIMES for k in range(lo, hi + 1))
    if not all_done:
        print('not all records present yet')
        return

    records = [done[(A, k)] for A, lo, hi in REGIMES for k in range(lo, hi + 1)]
    out_csv = BASE / 'regime_hierarchy_j13.csv'
    reused = validate_against_published(done, freshly_certified, out_csv)
    print('published checkpoint records crosschecked:', reused, flush=True)
    with out_csv.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(records[0]))
        w.writeheader()
        w.writerows(records)
    boundaries = []
    for A, lo, hi in REGIMES:
        boundaries.append({'A': A, 'k': lo - 1, 'n': falsify(lo - 1, A),
                           'side': 'lower'})
        boundaries.append({'A': A, 'k': hi + 1, 'n': falsify(hi + 1, A),
                           'side': 'upper'})
    A, k = COLLAPSE
    assert certify(k, A)
    boundaries.append({'A': A, 'k': A, 'n': falsify(A, A), 'side': 'collapse'})
    summary = {'regimes': [{'A': A, 'k_min': lo, 'k_max': hi, 'count': hi - lo + 1}
                           for A, lo, hi in REGIMES],
               'collapse_only': [{'A': A, 'k': k}],
               'boundaries': boundaries,
               'certificates': len(records),
               'all_passed': True,
               'certificate_csv_sha256': hashlib.sha256(out_csv.read_bytes()).hexdigest()}
    (BASE / 'regime_hierarchy_j13_summary.json').write_text(
        json.dumps(summary, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'certificates': len(records),
                      'sha256': summary['certificate_csv_sha256']}, indent=2))


if __name__ == '__main__':
    main()
