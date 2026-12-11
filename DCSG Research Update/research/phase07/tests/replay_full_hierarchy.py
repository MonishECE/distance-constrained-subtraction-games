#!/usr/bin/env python3
"""Restartable, INDEPENDENT full-range fixed-parameter certificate verifier.

This script calculates every state window from the game recurrence.
It does not use or trust the published certificate CSV as an oracle.
Each successful line contains a new exact repeated-window witness and a
complete finite starting-position bridge for that parameter pair.

Run from the overlay root:
    python tests/replay_full_hierarchy.py --max-seconds 30
    python tests/replay_full_hierarchy.py --max-seconds 30
    python tests/replay_full_hierarchy.py --status
    python tests/replay_full_hierarchy.py --all

'--all' can take substantial time; it runs in the foreground, not background.
The script never writes to the original repository or modifies its tables.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


import argparse
import hashlib
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from time import monotonic

from independent_hierarchy_audit import REGIMES, certify

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CHECKPOINT = ROOT / 'artifacts' / 'full_hierarchy_replay.jsonl'
DEFAULT_SUMMARY = ROOT / 'artifacts' / 'full_hierarchy_replay_summary.json'


def targets():
    """Unique required (A,k) values, derived from theorem statement."""
    values = [(j, kind, A, k) for j, kind, A, lo, hi in REGIMES
              for k in range(lo, hi + 1)]
    assert len(values) == 10_323, len(values)
    assert len({(A, k) for _, _, A, k in values}) == len(values)
    return values


def read_checkpoint(path: Path, expected):
    completed = {}
    errors = []
    if not path.is_file():
        return completed, errors
    data = path.read_bytes()
    if data and not data.endswith(b'\n'):
        last_break = data.rfind(b'\n')
        tail = data[last_break + 1:]
        try:
            json.loads(tail)
        except (json.JSONDecodeError, UnicodeDecodeError):
            data = data[:last_break + 1]
        else:
            data += b'\n'
        path.write_bytes(data)
    for lineno, line in enumerate(data.decode('utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            key = (row['A'], row['k'])
            if key not in expected:
                raise ValueError('parameter not in stated interval')
            if key in completed:
                if completed[key] != row:
                    raise ValueError('conflicting duplicate entry')
                continue
            if row.get('status') != 'PASS':
                raise ValueError('nonpassing result')
            if row['p'] != 2*row['k'] + row['A'] + 2:
                raise ValueError('period field invalid')
            if row['bridge'] != row['t'] + row['k'] + row['p'] - 1:
                raise ValueError('bridge field invalid')
            if not (0 <= row['t'] <= 2*row['p']):
                raise ValueError('window start invalid')
            completed[key] = row
        except (KeyError, ValueError, TypeError, json.JSONDecodeError) as exc:
            errors.append(f'line {lineno}: {exc}')
    return completed, errors


def summarize(target_list, completed, bad_rows, checkpoint):
    by_group = []
    for j, kind, A, lo, hi in REGIMES:
        done = sum((A, k) in completed for k in range(lo, hi+1))
        by_group.append(dict(j=j, kind=kind, A=A, passed=done,
                             total=hi-lo+1, still_to_run=hi-lo+1-done))
    summary = {
        'method': 'fresh independently implemented event-driven game solver, '
                  'exact k-row equality and induction bridge',
        'scope': 'FIXED-PARAMETER computational proof checks; '
                 'NOT a uniform symbolic parameter theorem',
        'expected_total': len(target_list),
        'verified_total': len(completed),
        'remaining_total': len(target_list)-len(completed),
        'complete': len(completed)==len(target_list) and not bad_rows,
        'checkpoint_path': str(checkpoint),
        'checkpoint_errors': bad_rows,
        'intervals': by_group,
    }
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--checkpoint', type=Path, default=DEFAULT_CHECKPOINT)
    parser.add_argument('--summary', type=Path, default=DEFAULT_SUMMARY)
    parser.add_argument('--status', action='store_true')
    parser.add_argument('--max-seconds', type=float, default=30.0)
    parser.add_argument('--max-cases', type=int, default=0,
                        help='0 = no case cap; note the time cap still applies')
    parser.add_argument('--all', action='store_true',
                        help='No time or case cap: may be slow')
    parser.add_argument('--j', type=int, default=0,
                        help='Only compute one odd-index group; overall status still covers all')
    args = parser.parse_args()
    target_list = targets()
    expected = {(A, k) for _,_,A,k in target_list}
    completed, errors = read_checkpoint(args.checkpoint, expected)
    if errors:
        raise SystemExit('CHECKPOINT INVALID: ' + '; '.join(errors[:10]))
    start = monotonic()
    new_count = 0
    if not args.status:
        args.checkpoint.parent.mkdir(parents=True, exist_ok=True)
        with args.checkpoint.open('a', encoding='utf-8') as handle:
            for j, kind, A, k in target_list:
                if args.j and j != args.j:
                    continue
                if (A,k) in completed:
                    continue
                if not args.all and ((args.max_cases and new_count >= args.max_cases)
                                     or monotonic()-start >= args.max_seconds):
                    break
                result = certify(k, A)  # fully recompute from scratch
                assert result['k']==k and result['A']==A
                record = {'status':'PASS', **result,
                          'checked_utc':datetime.now(timezone.utc).isoformat(),
                          'method':'independent_window_bridge_v1'}
                handle.write(json.dumps(record, separators=(',', ':')) + '\n')
                handle.flush()  # preserve every passing witness after interruption
                completed[(A, k)] = record
                new_count += 1
                if new_count % 100 == 0:
                    print(f'PASS newly={new_count} cumulative={len(completed)}/10323',flush=True)
    summary = summarize(target_list, completed, [], args.checkpoint)
    summary['newly_verified_this_run'] = new_count
    summary['elapsed_seconds_this_run'] = round(monotonic()-start, 3)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k:summary[k] for k in
            ('verified_total','remaining_total','newly_verified_this_run',
             'complete','elapsed_seconds_this_run')},indent=2))
    print('Status: independent exact witnesses, no published CSV treated as ground truth')


if __name__=='__main__':
    main()
