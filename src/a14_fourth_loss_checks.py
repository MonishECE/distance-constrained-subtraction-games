#!/usr/bin/env python3
"""Independent A=14 fourth-loss checks and the additional k=13 certificate."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
sys.path.insert(0, str(ROOT / 'methodology/theorem_B'))
from fast_solver import fast_interval_solver
from verify_hierarchy import certify, falsify, find_window, targets
from verify_theorems_ab import interval_solver, naive_solver

EXPECTED = {10: [14, 25, 36, 47], 11: [14, 26, 38, 52],
            12: [14, 27, 40, 53], 13: [14, 28, 42, 56]}
CENTRAL_WITNESSES = {
    10: [{'r': 5, 'q': 9, 'v': 33, 'row': [9]},
         {'r': 6, 'q': 2, 'v': 39, 'row': [2]}],
    12: [{'r': 6, 'q': 3, 'v': 44, 'row': [3]},
         {'r': 7, 'q': 10, 'v': 36, 'row': [10]}],
}


def first_positive(starts, count):
    return [n for n in range(1, len(starts)) if starts[n]][:count]


def check_k13():
    k, a = 13, 14
    p = 2*k+a+2
    full_period = 5*p
    upto = 4*full_period + 2*k + 10
    rows, starts = fast_interval_solver(k, 1, upto)
    t = find_window(rows, k, full_period)
    if t is None:
        raise RuntimeError('Expected the A=14,k=13 full-state period-210 witness')
    bridge = t+k+full_period-1
    for n in range(bridge+1):
        if starts[n] != targets(k, a, n, p):
            raise RuntimeError(f'A=14,k=13 template bridge failure at n={n}')
        if starts[n] != (n % a == 0):
            raise RuntimeError(f'A=14,k=13 least-period bridge failure at n={n}')
    if any(rows[n] != rows[n+full_period] for n in range(t, upto-full_period+1)):
        raise RuntimeError('A=14,k=13 row repetition failure')
    reference = interval_solver(k, 1, bridge)
    direct = naive_solver(k, 1, bridge)
    if (rows[:bridge+1], starts[:bridge+1]) != reference or reference != direct:
        raise RuntimeError('A=14,k=13 independent solver mismatch')
    return {'k': k, 'A': a, 'candidate_period': p, 'full_state_period': full_period,
            'window_start': t, 'bridge_through_inclusive': bridge,
            'least_start_period': a, 'status': 'FIXED_K_CERTIFICATE_PLUS_INDUCTION',
            'independent_solvers': ['event', 'interval', 'direct_boolean']}


def run():
    records = []
    for k, expected in EXPECTED.items():
        rows, starts = fast_interval_solver(k, 1, expected[-1])
        reference = interval_solver(k, 1, expected[-1])
        direct = naive_solver(k, 1, expected[-1])
        if (rows, starts) != reference or reference != direct:
            raise RuntimeError(f'Independent solver mismatch at A=14,k={k}')
        actual = first_positive(starts, 4)
        if actual != expected:
            raise RuntimeError(f'Fourth-loss mismatch at k={k}: {actual} != {expected}')
        record = {'k': k, 'A': 14, 'first_four_positive_losses': actual,
                  'independent_solvers': ['event', 'interval', 'direct_boolean']}
        if k in CENTRAL_WITNESSES:
            if falsify(k, 14) != expected[-1]:
                raise RuntimeError(f'Unexpected first template failure at k={k}')
            witnesses = CENTRAL_WITNESSES[k]
            for witness in witnesses:
                row = [s for s in range(1, k+1) if rows[witness['v']] & (1 << (s-1))]
                if row != witness['row'] or abs(witness['q']-witness['r']) <= 1:
                    raise RuntimeError(f'Central witness mismatch at k={k}: {witness}')
            record.update(template_first_failure=expected[-1], central_witnesses=witnesses,
                          fourth_loss_status='FINITE_RECURRENCE_ROW_PROOF_PLUS_SPACING_REDUCTION')
        elif k == 11:
            certificate = certify(11, 14)
            record.update(template_first_failure=None,
                          least_start_period=certificate['least_start_period'],
                          fourth_loss_status='FOLLOWS_EXISTING_FIXED_K_TEMPLATE_CERTIFICATE')
        else:
            record.update(template_first_failure=None, least_start_period=14,
                          fourth_loss_status='FOLLOWS_ADDITIONAL_FIXED_K_TEMPLATE_CERTIFICATE')
        records.append(record)
    return {
        'scope': 'A=14 fourth-positive-loss outcomes for k=10..13, independently recomputed. '
                 'The k=13 full template is an additional fixed-k certificate and is not '
                 'included in the earlier 10323-pair count. No uniform fourth-loss theorem is claimed.',
        'records': records,
        'additional_k13_template_certificate': check_k13(),
        'row_identities': 'Q_33(10), Q_39(10), Q_44(12), and Q_36(12) '
                          'are derived by an explicit finite recurrence table in '
                          'notes/A14_FOURTH_LOSS.md.',
        'next_step': 'Use the fourth-loss cases to test a family-0 post-third-loss '
                     'row invariant. No parameter-uniform theorem is claimed.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    report = run()
    text = json.dumps(report, indent=2) + '\n'
    if args.out:
        args.out.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()
