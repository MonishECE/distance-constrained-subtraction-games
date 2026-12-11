#!/usr/bin/env python3
"""Audit the 2012 Gurvich report against the exact D(k,m) recurrence.

The report's P_k shorthand is compared with the game's *largest allowed
removal*, not inferred from its distinct internal parameter K. These are
finite numerical checks. They do not create any novelty claim or an
infinite-n proof for a guessed period.

Run from the overlay or project root:
    python tests/prior_art_overlap_audit.py
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


from independent_b_audit import direct_solver
from independent_hierarchy_audit import event_solver


def check_known_prior_samples():
    # Gurvich RUTCOR RRR 1-2012, pp. 6-7: samples from experimental tables.
    examples = (
        (5, 0, (0, 7, 13, 20, 26, 33, 39)),
        (7, 0, (0, 9, 17, 25, 34, 42, 50)),
        (57, 1, (0, 58, 187, 245, 303, 361)),
        (58, 1, (0, 86, 145, 204)),
        (59, 1, (0, 86, 146, 206)),
    )
    for k, m, initial in examples:
        _, starts = event_solver(k, m, max(initial) + 2)
        actual = tuple(n for n, v in enumerate(starts) if v)[:len(initial)]
        assert actual == initial, (k, m, actual, initial)
    return len(examples)


def check_previous_2012_extrapolation():
    # The displayed expression at k=57 suggests period 361 with 5 residues.
    # This is an experimental pattern, NOT a theorem in the 2012 paper.
    k, m, n = 57, 1, 419
    period = 361
    claimed_residues = {0, 58, 187, 245, 303}
    assert n % period == 58 and n % period in claimed_residues

    q, starts = direct_solver(k, m, n)
    codes, event_starts = event_solver(k, m, n)
    assert all(starts[i] == bool(event_starts[i]) for i in range(n+1))
    for i, row in enumerate(q):
        if len(row) == k:
            code = -1
        elif not row:
            code = 0
        else:
            assert tuple(sorted(row)) == tuple(range(min(row), max(row)+1))
            code = 1+(min(row)-1)*k+max(row)
        assert codes[i] == code, ('state-row mismatch', i)

    assert starts[361] and starts[58]
    assert not starts[n]
    assert q[390] == {28, 29, 30}
    replies = {r for r in range(1,k+1) if r in q[n-r]}
    assert replies == {29}
    # Removing 29 leads to state (390,29), a losing full state.
    return {'parameter': 'D(57,1)', 'heap': n,
            'reported_period': period, 'reported_residue': 58,
            'actual_start': 'WINNING', 'winning_removal': 29,
            'child_state': '(390,29)', 'child_P_row': [28,29,30]}


def check_2012_b_patterns():
    # The 2012 report already prints the k=58 and k=59 residue patterns.
    # Theorem B proves both and extends them through k=78 using certificates.
    for k, p, residues in [(58,204,{0,86,145}), (59,206,{0,86,146})]:
        _, starts = event_solver(k,1,4*p)
        assert all(bool(starts[n]) == (n%p in residues) for n in range(4*p+1))
    return 2


def check_gurvich_m0_baseline():
    # Known (not novel): if v_2(k+1) is even, the unrestricted starting
    # P positions for m=0 are exactly multiples of k+1.
    tested = 0
    for k in range(2,41):
        d = k+1
        t = d
        v2 = 0
        while t % 2 == 0:
            v2 += 1
            t //= 2
        if v2 % 2:
            continue
        q, starts = direct_solver(k, 0, 4*d)
        assert all(starts[n] == (n % d == 0) for n in range(4*d+1)), k
        tested += 1
    return tested


def main():
    print('PASS: prior report sample sequences',check_known_prior_samples())
    print('PASS: independently checked k=57 counterexample',check_previous_2012_extrapolation())
    print('PASS: prior k=58,59 patterns match four proposed periods',check_2012_b_patterns())
    print('PASS: Gurvich known m=0 parameter cases',check_gurvich_m0_baseline())
    print('STATUS: finite checks only; do not claim published theorem was refuted')


if __name__ == '__main__':
    main()
