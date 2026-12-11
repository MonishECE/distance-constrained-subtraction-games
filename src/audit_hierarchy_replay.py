#!/usr/bin/env python3
"""Compare all independent C++ hierarchy witnesses with the published CSVs."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def read_csv(path):
    with path.open(newline='', encoding='utf-8') as handle:
        return [{key: int(value) for key, value in row.items()}
                for row in csv.DictReader(handle)]


def family(A):
    for j in range(3, 62, 2):
        for kind, multiplier in ((0, 5), (1, 8), (2, 11)):
            if A == (2 + multiplier * (1 << j)) // 3:
                return j, kind
    raise RuntimeError(f'Parameter A={A} is not in a stated hierarchy family')


def expected_records(root, include_collapses=False):
    base = root / 'data/certificates'
    published = []
    collapse_parameters = []
    for csv_name, summary_name in (
            ('regime_hierarchy_certificates.csv', 'regime_hierarchy_summary.json'),
            ('regime_hierarchy_j13.csv', 'regime_hierarchy_j13_summary.json')):
        csv_path = base / csv_name
        summary = read_json(base / summary_name)
        actual_hash = hashlib.sha256(csv_path.read_bytes()).hexdigest()
        if actual_hash != summary['certificate_csv_sha256']:
            raise RuntimeError(f'Published CSV hash mismatch: {csv_name}')
        rows = read_csv(csv_path)
        if len(rows) != summary['certificates']:
            raise RuntimeError(f'Published CSV count mismatch: {csv_name}')
        published.extend(rows)
        collapse_parameters.extend((item['A'], item['k'])
                                   for item in summary.get('collapse_only', []))
    if len(published) != 10323:
        raise RuntimeError(f'Expected 10323 published records, found {len(published)}')
    expected = []
    seen = set()
    for row in published:
        key = (row['A'], row['k'])
        if key in seen:
            raise RuntimeError(f'Duplicate published parameter: {key}')
        seen.add(key)
        j, kind = family(row['A'])
        p = 2 * row['k'] + row['A'] + 2
        if (row['period'] != p or not 0 <= row['window_start'] <= 2*p or
                row['bridge'] != row['window_start'] + row['k'] + p - 1 or
                row['max_n_checked'] < row['bridge'] or
                row['least_start_period'] != (row['A'] if row['k'] == row['A']-1 else p)):
            raise RuntimeError(f'Invalid published metadata: {key}')
        expected.append((j, kind, row['k'], row['A'], p,
                         row['window_start'], row['bridge']))
    if include_collapses:
        if len(collapse_parameters) != 8:
            raise RuntimeError(f'Expected eight separate collapses, found {len(collapse_parameters)}')
        collapse_path = base / 'collapse_checks.json'
        if not collapse_path.is_file():
            raise RuntimeError(f'Missing required collapse evidence: {collapse_path}')
        collapse_rows = read_json(collapse_path)['records']
        collapse_witnesses = {(row['A'], row['k']): row for row in collapse_rows}
        if (len(collapse_rows) != 8 or
                set(collapse_witnesses) != set(collapse_parameters)):
            raise RuntimeError('collapse_checks.json has wrong or duplicate parameters')
        required_fields = {'k', 'A', 'period', 'window_start', 'bridge',
                           'least_start_period', 'max_n_checked', 'upper_failure'}
        for A, k in collapse_parameters:
            j, kind = (0, 2) if A in (6, 8) else family(A)
            p = 2*k+A+2
            witness = collapse_witnesses[(A, k)]
            numeric = [witness.get(field) for field in
                       ('k', 'A', 'period', 'window_start', 'bridge',
                        'least_start_period', 'max_n_checked')]
            if (set(witness) != required_fields or
                    any(type(value) is not int for value in numeric) or
                    witness['period'] != p or not 0 <= witness['window_start'] <= 2*p or
                    witness['bridge'] != witness['window_start']+k+p-1 or
                    witness['least_start_period'] != A or
                    witness['max_n_checked'] < witness['bridge'] or
                    witness['upper_failure'] != {'k': A, 'first_n': A}):
                raise RuntimeError(f'Invalid collapse evidence: {(A, k)}')
            expected.append((j, kind, k, A, p,
                             witness['window_start'], witness['bridge']))
    return expected


def audit(root, replay_path):
    replay = [json.loads(line) for line in replay_path.read_text(encoding='utf-8').splitlines()
              if line.strip()]
    expected = expected_records(root, include_collapses=len(replay) == 10331)
    if len(replay) != len(expected):
        raise RuntimeError(f'Replay count {len(replay)} does not equal {len(expected)}')
    required = {'status', 'index', 'j', 'kind', 'k', 'A', 'p', 't', 'bridge'}
    for index, (actual, wanted) in enumerate(zip(replay, expected)):
        numeric_fields = ('index', 'j', 'kind', 'k', 'A', 'p', 't', 'bridge')
        if (set(actual) != required or actual['status'] != 'PASS' or
                any(type(actual.get(field)) is not int for field in numeric_fields) or
                actual['index'] != index):
            raise RuntimeError(f'Invalid replay record at index {index}')
        values = tuple(actual[key] for key in ('j', 'kind', 'k', 'A', 'p', 't', 'bridge'))
        if values != wanted:
            raise RuntimeError(f'Replay/published mismatch at index {index}: {values} != {wanted}')
    collapse_count = len(replay) - 10323
    return {
        'status': 'PASS',
        'scope': 'All 10323 interval witnesses recomputed by independent C++17 DP '
                 'and compared with both published CSV files. Separate collapses are '
                 'also recomputed when supplied. Not a uniform symbolic theorem.',
        'certificates': len(replay),
        'interval_certificates': 10323,
        'collapse_certificates': collapse_count,
        'earlier_through_j11': sum(expected[index][0] <= 11 for index in range(10323)),
        'j13': sum(expected[index][0] == 13 for index in range(10323)),
        'replay_sha256': hashlib.sha256(replay_path.read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('replay', type=Path, help='JSONL produced by replay_hierarchy_cpp.cpp')
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    report = audit(args.root.resolve(), args.replay.resolve())
    text = json.dumps(report, indent=2) + '\n'
    if args.report:
        args.report.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()
