#!/usr/bin/env python3
"""Independent verification of key facts and worked examples in the simplified package.

This script uses only the Python standard library.  It contains its own direct
legal-move solvers, written from the rules of the game and from sets.  It does
not import the repository solvers under src/ or methodology/.

It checks the asserted numerical facts for the worked examples, the example
headings in WORKED_EXAMPLES.md, and one displayed sequence in THEOREM_C.md.
It does not parse every number in the prose guides.

Run from the repository root:
    python simplified/verify_examples.py

The script refuses optimized mode (-O / -OO / PYTHONOPTIMIZE), because Python
removes assertions in that mode.
"""
from __future__ import annotations

import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError(
        "Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE"
    )

CHECKS = 0


def expect(condition: bool, message: str) -> None:
    """Check one fact and count it."""
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def full_row(k: int) -> frozenset[int]:
    return frozenset(range(1, k + 1))


def finite_rows(k: int, m: int, upto: int):
    """Direct legal-move solver for D(k,m).

    rows[n] is the set of previous removals s in {1,...,k} for which (n,s)
    is a P-position.  starts[n] is True iff the unrestricted start n is P.
    A_sets[n] is the set of removals r that move to a P-position.
    No interval formula is used here.
    """
    if k < 1 or m < 0 or upto < 0:
        raise ValueError("Require k>=1, m>=0, upto>=0")
    rows = [full_row(k)]
    starts = [True]
    A_sets = [frozenset()]
    for n in range(1, upto + 1):
        A = frozenset(
            r for r in range(1, min(k, n) + 1) if r in rows[n - r]
        )
        A_sets.append(A)
        starts.append(not A)
        if not A:
            rows.append(full_row(k))
        else:
            # (n,s) is P iff no legal move from (n,s) reaches a P-state.
            rows.append(
                frozenset(
                    s
                    for s in range(1, k + 1)
                    if all(abs(r - s) <= m for r in A)
                )
            )
    return rows, starts, A_sets


def universal_rows(upto: int):
    """Direct legal-move solver for the universal game D(infinity,1).

    Rows are computed for previous removals s in {1,...,upto+2}.  This range
    is large enough to contain every row Q_n = [n-1,n+1] for n <= upto.
    """
    if upto < 0:
        raise ValueError("Require upto>=0")
    universe = frozenset(range(1, upto + 3))
    rows = [universe]
    starts = [True]
    A_sets = [frozenset()]
    for n in range(1, upto + 1):
        A = frozenset(r for r in range(1, n + 1) if r in rows[n - r])
        A_sets.append(A)
        starts.append(not A)
        if not A:
            rows.append(universe)
        else:
            rows.append(
                frozenset(
                    s
                    for s in universe
                    if all(abs(r - s) <= 1 for r in A)
                )
            )
    return rows, starts, A_sets


def interval_formula(A: frozenset[int], k: int, m: int) -> frozenset[int]:
    """Theorem A formula, used only to compare with the direct solver."""
    if not A:
        return full_row(k)
    low = max(1, max(A) - m)
    high = min(k, min(A) + m)
    if low > high:
        return frozenset()
    return frozenset(range(low, high + 1))


def template(k: int, A: int, n: int) -> bool:
    """The three-residue starting-position template T(k,A)."""
    p = 2 * k + A + 2
    return (n % p) in (0, A, k + A + 1)


def first_template_mismatch(k: int, A: int, limit: int) -> int:
    """First n <= limit where the template disagrees with the direct solver."""
    _, starts, _ = finite_rows(k, 1, limit)
    for n in range(limit + 1):
        if starts[n] != template(k, A, n):
            return n
    raise AssertionError(f"No mismatch found for k={k}, A={A} up to n={limit}")


def check_rules() -> None:
    print("Checking game rules and small examples ...")
    expect([r for r in range(1, 6) if abs(r - 3) > 1] == [1, 5],
           "D(5,1), s=3: legal removals are 1 and 5")
    expect([r for r in range(1, 6) if abs(r - 3) > 2] == [],
           "D(5,2), s=3: no legal removal (rejected impact-paper example)")
    expect([r for r in range(1, 6) if abs(r - 4) > 1] == [1, 2],
           "D(7,1), n=5, s=4: legal removals are 1 and 2")
    for k in range(1, 9):
        for m in range(0, 5):
            rows, starts, A_sets = finite_rows(k, m, k)
            expect(rows[0] == full_row(k), f"Q_0 is full for k={k}, m={m}")
            expect(starts[0] is True, f"start 0 is P for k={k}, m={m}")
            expect(starts[1:] == [False] * k,
                   f"starts 1..k are N for k={k}, m={m}")

    # EX-A1: D(5,1)
    rows, starts, A_sets = finite_rows(5, 1, 8)
    expected_rows = [
        full_row(5), frozenset({1, 2}), frozenset({1, 2}), frozenset({2}),
        frozenset({3}), frozenset(), full_row(5), frozenset({2}),
        frozenset({1, 2, 3}),
    ]
    expected_A = [
        frozenset(), frozenset({1}), frozenset({1, 2}), frozenset({1, 2, 3}),
        frozenset({2, 4}), frozenset({2, 5}), frozenset(), frozenset({1, 3}),
        frozenset({2}),
    ]
    expected_starts = [True, False, False, False, False, False, True, False, False]
    expect(rows == expected_rows, "EX-A1 D(5,1) rows n=0..8")
    expect(A_sets == expected_A, "EX-A1 D(5,1) A_n n=0..8")
    expect(starts == expected_starts, "EX-A1 D(5,1) starts n=0..8")

    # EX-A3: D(7,1)
    rows, starts, A_sets = finite_rows(7, 1, 10)
    expect(rows[6] == frozenset({5, 6, 7}), "EX-A3 D(7,1) Q_6=[5,7]")
    expect(rows[7] == frozenset(), "EX-A3 D(7,1) Q_7 is empty")
    expect(rows[8] == full_row(7), "EX-A3 D(7,1) Q_8 is full")
    expect(rows[9] == frozenset({1, 2}) and rows[10] == frozenset({1, 2}),
           "EX-A3 D(7,1) Q_9=Q_10=[1,2]")
    expect(A_sets[7] == frozenset({3, 7}), "EX-A3 D(7,1) A_7={3,7}")
    expect(starts[8] is True and starts[6] is False and starts[9] is False,
           "EX-A3 D(7,1) starts at 6,8,9")

    # Practice-question facts
    rows, starts, A_sets = finite_rows(6, 2, 4)
    expect(A_sets[4] == frozenset({1, 2, 3, 4}), "D(6,2) A_4={1,2,3,4}")
    expect(rows[4] == frozenset({2, 3}), "D(6,2) Q_4={2,3}")
    rows, starts, A_sets = finite_rows(3, 1, 4)
    expect(A_sets[4] == frozenset({2}) and rows[4] == full_row(3),
           "D(3,1) A_4={2} can still give a full row Q_4={1,2,3}")
    expect(starts[4] is False, "D(3,1) start 4 is N")


def check_interval_theorem() -> None:
    print("Checking the interval formula, row shape, and size bound ...")
    cases = 0
    for k in range(1, 9):
        for m in range(0, 4):
            rows, _, A_sets = finite_rows(k, m, 60)
            for n in range(61):
                expect(rows[n] == interval_formula(A_sets[n], k, m),
                       f"interval formula k={k}, m={m}, n={n}")
                if rows[n] and len(rows[n]) < k:
                    xs = sorted(rows[n])
                    expect(xs == list(range(xs[0], xs[-1] + 1)),
                           f"non-full row is consecutive k={k}, m={m}, n={n}")
                    expect(len(rows[n]) <= 2 * m + 1,
                           f"non-full row size bound k={k}, m={m}, n={n}")
                cases += 1
    for k in range(1, 5):
        for m in range(0, 7):
            rows, _, A_sets = finite_rows(k, m, 30)
            for n in range(31):
                expect(rows[n] == interval_formula(A_sets[n], k, m),
                       f"interval formula wide m: k={k}, m={m}, n={n}")
                cases += 1
    print(f"  {cases} (k, m, n) row cases agree with the direct solver.")


def check_periodicity() -> None:
    print("Checking periodicity examples ...")
    # k=1, m=0: eventual, not pure, for starting positions.
    rows, starts, _ = finite_rows(1, 0, 20)
    expect(rows == [frozenset({1})] * 21, "k=1, m=0: rows are always {1}")
    expect(starts == [True] + [False] * 20,
           "k=1, m=0: starts are P, N, N, N, ...")
    expect(starts[1] == starts[2] and starts[0] != starts[1],
           "k=1, m=0: period 1 starts only at n=1, not at n=0")

    # D(5,1): row window t=3, p=6; starts are P at multiples of 6.
    rows, starts, _ = finite_rows(5, 1, 40)
    expect(rows[3:8] == rows[9:14], "D(5,1): Q_3..Q_7 = Q_9..Q_13")
    expect(all(rows[n] == rows[n + 6] for n in range(3, 41 - 6)),
           "D(5,1): rows repeat with period 6 from n=3")
    expect(all(starts[n] == (n % 6 == 0) for n in range(41)),
           "D(5,1): starts are P exactly at multiples of 6")
    expect(all(starts[n] == starts[n + 6] for n in range(3 + 5, 41 - 6)),
           "D(5,1): starts repeat with period 6 from n=t+k=8")

    # D(4,1): row window t=5, p=4; all positive starts are N.
    rows, starts, _ = finite_rows(4, 1, 40)
    expect(rows[5:9] == rows[9:13], "D(4,1): Q_5..Q_8 = Q_9..Q_12")
    expect(all(rows[n] == rows[n + 4] for n in range(5, 41 - 4)),
           "D(4,1): rows repeat with period 4 from n=5")
    expect(starts == [True] + [False] * 40,
           "D(4,1): only start 0 is P in 0..40")
    expect(all(starts[n] == starts[n + 4] for n in range(5 + 4, 41 - 4)),
           "D(4,1): starts repeat with period 4 from n=t+k=9")

    # D(2,0): pure period 3 from the start.
    rows, starts, _ = finite_rows(2, 0, 14)
    expected_rows = [full_row(2), frozenset({1}), frozenset()] * 5
    expect(rows == expected_rows, "D(2,0): row period 3 from n=0")
    expect(starts == [True, False, False] * 5,
           "D(2,0): start period 3 from n=0")


def check_theorem_b() -> None:
    print("Checking Theorem B worked examples (k=58 and boundaries) ...")
    k = 58
    p = 204
    residues = {0, 86, 145}
    rows, starts, _ = finite_rows(k, 1, 800)
    losing = [n for n in range(801) if starts[n]]
    expect(losing == [0, 86, 145, 204, 290, 349, 408, 494, 553, 612, 698, 757],
           "EX-B1: losing starts for D(58,1) through 800")
    expect(all(starts[n] == ((n % p) in residues) for n in range(801)),
           "EX-B1: k=58 residue formula through n=800")

    # Window and bridge certificate.
    t = 58
    expect(rows[t:t + k] == rows[t + p:t + p + k],
           "EX-B2: Q_58..Q_115 = Q_262..Q_319")
    expect(all(rows[n] == rows[n + p] for n in range(t, 801 - p)),
           "EX-B2: row repetition with period 204 from n=58")
    bridge = t + k + p - 1
    expect(bridge == 319, "EX-B2: bridge end is 319")
    expect(all(starts[n] == ((n % p) in residues) for n in range(bridge + 1)),
           "EX-B2: start formula through the bridge 0..319")
    expect(rows[58] == frozenset({57, 58}) and rows[262] == frozenset({57, 58}),
           "EX-B2: Q_58 = Q_262 = [57,58]")
    expect(rows[86] == full_row(58) and rows[290] == full_row(58),
           "EX-B2: Q_86 = Q_290 = full row")
    expect(rows[115] == frozenset() and rows[319] == frozenset(),
           "EX-B2: Q_115 = Q_319 = empty")
    expect(rows[145] == full_row(58), "EX-B2: Q_145 is the full row")

    # Least starting period: no nonzero shift of residues fixes the pattern.
    pattern = [n in residues for n in range(p)]
    expect(not any(all(pattern[n] == pattern[(n + d) % p] for n in range(p))
                   for d in range(1, p)),
           "EX-B3: 204 is the least starting period for k=58")

    # Full-state period argument check: 204 works; start period is 204.
    # Any eventual full-state period must be a multiple of the least start
    # period, so 204 is also the least full-state period.
    for d in (1, 2, 3, 4, 6, 12, 17, 34, 51, 68, 102):
        expect(not any(rows[tt:tt + k] == rows[tt + d:tt + d + k]
                       for tt in range(0, 801 - d - k + 1)),
               f"EX-B3: no row window repeats at smaller divisor d={d}")

    # Boundary failures.
    expect(first_template_mismatch(57, 86, 200) == 58,
           "EX-B5: k=57, A=86 first fails at n=58")
    _, starts57, _ = finite_rows(57, 1, 58)
    expect(starts57[58] is True and template(57, 86, 58) is False,
           "EX-B5: at k=57, n=58 is P but the template predicts N")
    expect(first_template_mismatch(79, 86, 550) == 492,
           "EX-B5: k=79, A=86 first fails at n=492")
    _, starts79, _ = finite_rows(79, 1, 492)
    expect(starts79[492] is False and template(79, 86, 492) is True,
           "EX-B5: at k=79, n=492 is N but the template predicts P")

    # Full-state period can exceed the least starting period: k=53, A=54.
    rows53, starts53, _ = finite_rows(53, 1, 400)
    losing53 = [n for n in range(351) if starts53[n]]
    expect(losing53 == [0, 54, 108, 162, 216, 270, 324],
           "EX-B4: D(53,1) losing starts through 350")
    expect(all(starts53[n] == (n % 54 == 0) for n in range(401)),
           "EX-B4: D(53,1) starts are P exactly at multiples of 54")
    expect(rows53[0:53] == rows53[162:215],
           "EX-B4: D(53,1) full-state window repeats at t=0 with p=162")
    expect(all(rows53[n] == rows53[n + 162] for n in range(0, 401 - 162)),
           "EX-B4: D(53,1) full-state period 162")
    expect(any(rows53[tt:tt + 53] == rows53[tt + 54:tt + 54 + 53]
               for tt in range(0, 401 - 54 - 53 + 1)) is False,
           "EX-B4: displacement 54 is not a full-state period for k=53")


def check_theorem_c() -> None:
    print("Checking Theorem C worked examples (universal rows and recurrence) ...")
    upto = 400
    rows, starts, A_sets = universal_rows(upto)
    bits = [1 if row else 0 for row in rows]

    base = [1, 1, 1, 1, 1, 0, 1, 0, 1, 1]
    expect(bits[:10] == base, "EX-C1: base values r(0..9)")
    expect(rows[1] == frozenset({1, 2}) and rows[2] == frozenset({1, 2}),
           "EX-C1: Q_1=Q_2={1,2}")
    expect(rows[3] == frozenset({2}) and rows[4] == frozenset({3}),
           "EX-C1: Q_3={2}, Q_4={3}")
    expect(rows[5] == frozenset() and rows[6] == frozenset({5, 6, 7}),
           "EX-C1: Q_5 empty, Q_6=[5,7]")
    expect(rows[7] == frozenset(), "EX-C1: Q_7 empty")
    expect(rows[8] == frozenset({7, 8, 9}) and rows[9] == frozenset({8, 9, 10}),
           "EX-C1: Q_8=[7,9], Q_9=[8,10]")

    expected_A = {
        5: {2, 5}, 6: {6}, 7: {3, 7}, 8: {8}, 9: {9}, 10: {10},
        11: {5, 11}, 12: {6, 12}, 13: {7, 13}, 14: {14}, 15: {7, 15},
    }
    for n, expected in expected_A.items():
        expect(set(A_sets[n]) == expected, f"EX-C1/C2: A_{n}={sorted(expected)}")

    for n in range(5, upto + 1):
        if bits[n]:
            expect(rows[n] == frozenset(range(n - 1, n + 2)),
                   f"EX-C1: Q_{n}=[n-1,n+1]")
        else:
            expect(rows[n] == frozenset(), f"EX-C1: Q_{n} empty")

    # Recurrence and its exact range.
    for t in range(5, upto // 2 + 1):
        expect(bits[2 * t] == 1 - bits[t], f"even recurrence t={t}")
        if 2 * t + 1 <= upto:
            expect(bits[2 * t + 1] == 1 - max(bits[t], bits[t + 1]),
                   f"odd recurrence t={t}")
    expect(bits[8] == 1 and 1 - bits[4] == 0,
           "EX-C4: even recurrence fails at t=4")
    expect(bits[9] == 1 and 1 - max(bits[4], bits[5]) == 0,
           "EX-C4: odd recurrence fails at t=4")
    expect(bits[10] == 1 - bits[5] and bits[11] == 1 - max(bits[5], bits[6]),
           "EX-C4: recurrence holds at t=5")

    expected_bits_42 = [
        1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
    ]
    expect(bits[:43] == expected_bits_42, "EX-C2: r(0..42)")

    # Document consistency: the displayed 43-bit sequence and example headings.
    sequence42 = "1111101011 1000100000 0011111000 1111111111 111"
    grouped = " ".join(
        "".join(str(b) for b in bits[a:b])
        for a, b in ((0, 10), (10, 20), (20, 30), (30, 40), (40, 43))
    )
    expect(sequence42 == grouped,
           "EX-C2: compact 43-bit sequence matches computed bits")
    guide_c = Path(__file__).with_name("THEOREM_C.md").read_text(encoding="utf-8")
    expect(sequence42 in guide_c,
           "THEOREM_C.md displays the correct r(0..42) sequence")
    worked_examples = Path(__file__).with_name("WORKED_EXAMPLES.md").read_text(encoding="utf-8")
    for ex_id in ("EX-A1", "EX-A2", "EX-A3", "EX-A4", "EX-A5",
                  "EX-B1", "EX-B2", "EX-B3", "EX-B4", "EX-B5",
                  "EX-C1", "EX-C2", "EX-C3", "EX-C4", "EX-C5", "EX-C6"):
        expect(f"### {ex_id}:" in worked_examples,
               f"WORKED_EXAMPLES.md has section {ex_id}")

    table = [
        (5, 0, 1, 1, 0), (6, 1, 0, 0, 0), (7, 0, 1, 1, 0), (8, 1, 1, 0, 0),
        (9, 1, 1, 0, 0), (10, 1, 0, 0, 0), (11, 0, 0, 1, 1), (12, 0, 0, 1, 1),
        (13, 0, 1, 1, 0), (14, 1, 0, 0, 0), (15, 0, 0, 1, 1),
    ]
    for t, rt, rt1, r2t, r2t1 in table:
        expect((bits[t], bits[t + 1], bits[2 * t], bits[2 * t + 1])
               == (rt, rt1, r2t, r2t1), f"EX-C2 table t={t}")

    expected_1runs = [(0, 4), (6, 6), (8, 10), (14, 14), (22, 26), (30, 42),
                      (54, 58), (86, 106), (118, 170)]
    runs = []
    value, start = bits[0], 0
    for n in range(1, 171):
        if bits[n] != value:
            if value == 1:
                runs.append((start, n - 1))
            value, start = bits[n], n
    if value == 1:
        runs.append((start, 170))
    expect(runs == expected_1runs, "EX-C5: maximal 1-runs through 170")
    expect(bits[11] == 0 and bits[12] == 0 and bits[22] == 1 and bits[23] == 1
           and bits[27] == 0, "practice recurrence values")
    expect(bits[54] == 1 and bits[86] == 1 and bits[145] == 1,
           "indicator values r(54), r(86), r(145)")

    # Universal starts are P only at n=0.
    expect([n for n in range(upto + 1) if starts[n]] == [0],
           "universal game: only start 0 is P")
    # Finite rows for n <= k restrict the universal row.
    k = 30
    frows, fstarts, _ = finite_rows(k, 1, k)
    for n in range(k + 1):
        expect(frows[n] == frozenset(s for s in rows[n] if s <= k),
               f"finite restriction of universal row n={n}")
    expect(fstarts == starts[:k + 1], "finite starts agree for n<=k")

    # Indicator r(n) is not a starting outcome.
    d58rows, d58starts, _ = finite_rows(58, 1, 203)
    expect(bits[1] == 1 and d58starts[1] is False,
           "r(1)=1 but start 1 is N")
    expect(bits[54] == 1 and d58starts[54] is False,
           "r(54)=1 but D(58,1) start 54 is N")
    expect(bits[86] == 1 and d58starts[86] is True,
           "r(86)=1 and D(58,1) start 86 is P")
    expect(bits[59] == 0 and d58starts[59] is False,
           "r(59)=0 and D(58,1) start 59 is N")
    d5rows, d5starts, _ = finite_rows(5, 1, 6)
    expect(d5starts[6] is True and d58starts[6] is False and starts[6] is False,
           "start 6: P in D(5,1), N in D(58,1), N in universal game")


def main() -> int:
    print("Independent verification of simplified worked examples")
    print("Python", sys.version.split()[0], "| assertions enabled")
    check_rules()
    check_interval_theorem()
    check_periodicity()
    check_theorem_b()
    check_theorem_c()
    print()
    print(f"PASS: {CHECKS} checks passed.")
    print("All numbers match the independent direct solvers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
