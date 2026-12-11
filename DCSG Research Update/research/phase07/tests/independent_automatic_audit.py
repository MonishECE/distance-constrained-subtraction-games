#!/usr/bin/env python3
"""Check a binary-automaton consequence of the published universal recurrence.

This test does not import any solver from the main repository.
It does not establish originality or the open finite-k upper-endpoint law.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


BASE = (1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1)  # r(0)..r(10)


def transition(pair: tuple[int, int], digit: int) -> tuple[int, int]:
    """Get V(2n+digit) from V(n), for n >= 5."""
    a, b = pair
    if digit == 0:
        return 1 - a, 1 - max(a, b)
    if digit == 1:
        return 1 - max(a, b), 1 - b
    raise ValueError("A binary digit must be 0 or 1")


def universal_binary(n: int) -> int:
    """Compute r(n) using O(log n) time and O(log n) temporary digits."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n <= 9:
        return BASE[n]
    digits: list[int] = []
    while n >= 10:
        digits.append(n & 1)
        n //= 2
    pair = (BASE[n], BASE[n + 1])
    for digit in reversed(digits):
        pair = transition(pair, digit)
    return pair[0]


def reference_recurrence(limit: int) -> bytearray:
    values = bytearray(limit + 1)
    values[:min(limit + 1, len(BASE))] = bytes(BASE[:min(limit + 1, len(BASE))])
    for n in range(10, limit + 1):
        a = n // 2
        if n % 2:
            values[n] = 1 - max(values[a], values[a + 1])
        else:
            values[n] = 1 - values[a]
    return values


def block_count_formula(t: int) -> int:
    """Exact sum of r(n) for 5*2^t <= n < 6*2^t."""
    if t < 0:
        raise ValueError("t must be nonnegative")
    return ((2 ** (t + 1) - 2) // 3 if t % 2 == 0
            else (2 ** t + 1) // 3)


def check_pair_counts(tmax: int = 64) -> int:
    """Count four automaton states at each depth without enumerating 2^t entries."""
    counts = {(0, 0): 0, (0, 1): 1, (1, 0): 0, (1, 1): 0}
    for t in range(tmax + 1):
        assert sum(counts.values()) == 2 ** t
        assert sum(a * count for (a, b), count in counts.items()) == block_count_formula(t), t
        # One nonuniform state exists at each depth, and its type alternates.
        assert counts[(0, 1)] + counts[(1, 0)] == 1
        assert counts[(0, 1)] == (1 if t % 2 == 0 else 0)
        next_counts = {pair: 0 for pair in counts}
        for pair, count in counts.items():
            for digit in (0, 1):
                next_counts[transition(pair, digit)] += count
        counts = next_counts
    return tmax + 1


def main() -> None:
    limit = 250_000
    reference = reference_recurrence(limit)
    assert all(universal_binary(n) == reference[n] for n in range(limit + 1))
    for t in range(0, 15):
        start = 5 * (2 ** t)
        end = 6 * (2 ** t)
        assert sum(reference[start:end]) == block_count_formula(t), t
    assert check_pair_counts(128) == 129
    for n in (10 ** 15 + 12345, 2 ** 256 + 3, 2 ** 4096 + 5000):
        assert universal_binary(n) in (0, 1)
    print("PASS: 250001 universal states match independent recurrence")
    print("PASS: 15 direct dyadic block sums match closed formulas")
    print("PASS: exact automaton counts through depth 128")
    print("PASS: logarithmic-time evaluator handles huge indices")


if __name__ == "__main__":
    main()
