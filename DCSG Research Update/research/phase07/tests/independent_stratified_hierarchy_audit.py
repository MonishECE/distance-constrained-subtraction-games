#!/usr/bin/env python3
"""Verify nine distributed parameter values in each nontrivial certified interval.

These are independent complete finite-window/bridge checks for fixed parameters.
This test does not verify every pair in the published 10323-pair corpus.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

from independent_hierarchy_audit import REGIMES, certify


def samples(lo: int, hi: int) -> list[int]:
    return sorted(set(lo + ((hi - lo) * j) // 8 for j in range(9)))


def main() -> None:
    total = 0
    for j, kind, A, lo, hi in REGIMES:
        chosen = samples(lo, hi)
        for k in chosen:
            out = certify(k, A)
            assert out['bridge'] == out['t'] + k + out['p'] - 1
            total += 1
        print(f'PASS j={j} kind={kind} A={A} tested {len(chosen)} spread-out parameters')
    print(f'PASS: {total} distinct fixed-parameter certificates across 12 intervals')
    print('NOT PROVED: uniform symbolic theorem across all j and k')
    print('NOT VERIFIED: 10323 published records in full')


if __name__ == '__main__':
    main()
