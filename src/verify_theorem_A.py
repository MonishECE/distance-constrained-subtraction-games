#!/usr/bin/env python3
"""Standalone verification of Theorem A: interval structure and eventual periodicity.

Checks, for every (k,m) in the searched rectangle:
  * interval recurrence == naive direct legal-move quantification == independent
    Sprague-Grundy solver  (small k,m cross-checks; exact integer arithmetic)
  * the k-row state window repeats within the searched range  (pigeonhole made
    concrete), and rows repeat to the end of the range
Standard library only. Outputs a JSON certificate with the verified range.
"""
import argparse
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

sys.path.insert(0, str(Path(__file__).resolve().parent))
from full_state_analysis import direct_sg_pn  # independent SG solver, same recurrence


def interval_solver(k, m, upto):
    """Exact interval recurrence from Theorem A. Bit s-1 of rows[n] means (n,s) is P."""
    if k < 1 or m < 0 or upto < 0:
        raise ValueError('Require k>=1, m>=0, upto>=0')
    full = (1 << k) - 1
    rows = [full]
    starts = [True]
    for n in range(1, upto + 1):
        limit = min(k, n)
        moves = [r for r in range(1, limit + 1)
                 if rows[n - r] & (1 << (r - 1))]
        starts.append(not moves)
        if not moves:
            rows.append(full)
        else:
            lo = max(1, max(moves) - m)
            hi = min(k, min(moves) + m)
            rows.append(0 if lo > hi else ((1 << (hi - lo + 1)) - 1) << (lo - 1))
    return rows, starts


def naive_solver(k, m, upto):
    """Independent direct legal-move quantification; no interval construction."""
    if k < 1 or m < 0 or upto < 0:
        raise ValueError('Require k>=1, m>=0, upto>=0')
    states = [[True] * (k + 1)]
    starts = [True]
    for n in range(1, upto + 1):
        limit = min(k, n)
        states.append([False] + [not any(
            abs(r - s) > m and states[n - r][r]
            for r in range(1, limit + 1)) for s in range(1, k + 1)])
        starts.append(not any(states[n - r][r] for r in range(1, limit + 1)))
    return [sum(1 << (s - 1) for s in range(1, k + 1) if row[s])
            for row in states], starts


def find_repeated_window(rows, k, upto):
    """Return (preperiod, period) for the first repeated k-row window, or None.

    Two identical k-row windows imply all later rows repeat by deterministic
    finite memory (Lemma: finite-memory recurrence).
    """
    seen = {}
    for end in range(k - 1, upto + 1):
        start = end - k + 1
        window = tuple(rows[start:end + 1])
        if window in seen:
            old_end = seen[window]
            return old_end - k + 1, end - old_end
        seen[window] = end
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--k-min', type=int, default=1)
    parser.add_argument('--k-max', type=int, default=12)
    parser.add_argument('--m-min', type=int, default=0)
    parser.add_argument('--m-max', type=int, default=4)
    parser.add_argument('--upto', type=int, default=5000,
                        help='verified through this n (stated range)')
    parser.add_argument('--out', type=Path,
                        default=Path('data/certificates/theorem_A_verification.json'))
    args = parser.parse_args()
    if not (1 <= args.k_min <= args.k_max):
        parser.error('Require 1 <= k-min <= k-max')
    if not (0 <= args.m_min <= args.m_max) or args.upto < 0:
        parser.error('Require 0 <= m-min <= m-max and upto >= 0')

    records = []
    for k in range(args.k_min, args.k_max + 1):
        for m in range(args.m_min, args.m_max + 1):
            rows, starts = interval_solver(k, m, args.upto)
            nrows, nstarts = naive_solver(k, m, args.upto)
            srows, sstarts = direct_sg_pn(k, args.upto, m)
            assert rows == nrows, ('interval vs naive', k, m)
            assert starts == nstarts, ('starts vs naive', k, m)
            assert rows == srows, ('interval vs SG', k, m)
            assert starts == sstarts, ('starts vs SG', k, m)

            found = find_repeated_window(rows, k, args.upto)
            if found is None:
                raise RuntimeError(f'No repeated {k}-row window through n={args.upto}; '
                                   'increase --upto before claiming verification')
            preperiod, period = found
            # repetition holds through the end of the stated range
            assert all(rows[n] == rows[n + period]
                       for n in range(preperiod, args.upto - period + 1)), (
                           'repeat to end of range', k, m)
            records.append(dict(k=k, m=m, upto=args.upto,
                                period=period, preperiod=preperiod,
                                crosscheck='PASS'))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(records, indent=2) + '\n', encoding='utf-8')
    print(f'PASS: {len(records)} (k,m) pairs verified through n={args.upto}')
    for rec in records:
        print(f"  k={rec['k']} m={rec['m']}: period={rec['period']} "
              f"preperiod={rec['preperiod']}")


if __name__ == '__main__':
    main()
