#!/usr/bin/env python3
"""Reproducible benchmark: state-by-state solver vs Theorem A interval solver.

The benchmark compares three exact solvers for the same game D(k,m), up to heap
size N, using the same bit-mask row representation:

1. state_by_state: the traditional state-by-state dynamic program.  For every
   pair (n, s) it scans candidate removals r and tests legality and the child
   state.  It stops early when it finds a move to a P-state.
2. interval_solver: the Theorem A recurrence.  For each heap n it scans each
   removal r once, tests whether r is in Q_(n-r), and builds the whole row
   from the interval formula.  There is no loop over s.
3. fast_interval_solver: the event-driven interval solver already in the
   original repository (src/fast_solver.py).  It is a further optimization
   that uses the interval structure.  It is included as a reference point.

Reported counts:
* "checks" counts candidate removal tests.  For the state-by-state method one
  check is one (state s, candidate removal r) test.  For the interval method
  one check is one (heap n, candidate removal r) membership test.  These counts
  are deterministic.
* Times are wall-clock seconds, median of --repeats runs.  They depend on the
  machine and on Python.

Run from the repository root:
    python simplified/benchmark_interval.py

Standard library only.  The script refuses optimized mode (-O / -OO /
PYTHONOPTIMIZE), because Python removes assertions in that mode.
"""
from __future__ import annotations

import argparse
import csv
import statistics
import sys
import time
from pathlib import Path

if not __debug__:
    raise RuntimeError(
        "Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE"
    )

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from fast_solver import fast_interval_solver  # noqa: E402


def state_by_state(k: int, m: int, n_max: int, count: bool = False):
    """Traditional state-by-state DP with bit-mask rows."""
    full = (1 << k) - 1
    rows = [full]
    starts = [True]
    checks = 0
    for n in range(1, n_max + 1):
        limit = min(k, n)
        row = 0
        for s in range(1, k + 1):
            is_p = True
            for r in range(1, limit + 1):
                if count:
                    checks += 1
                if abs(r - s) > m and (rows[n - r] >> (r - 1)) & 1:
                    is_p = False
                    break
            if is_p:
                row |= 1 << (s - 1)
        rows.append(row)
        start_p = True
        for r in range(1, limit + 1):
            if (rows[n - r] >> (r - 1)) & 1:
                start_p = False
                break
        starts.append(start_p)
    return rows, starts, checks


def interval_solver(k: int, m: int, n_max: int, count: bool = False):
    """Theorem A interval recurrence with bit-mask rows."""
    full = (1 << k) - 1
    rows = [full]
    starts = [True]
    checks = 0
    for n in range(1, n_max + 1):
        limit = min(k, n)
        found = 0
        min_a = 0
        max_a = 0
        for r in range(1, limit + 1):
            if count:
                checks += 1
            if (rows[n - r] >> (r - 1)) & 1:
                if found == 0 or r < min_a:
                    min_a = r
                if r > max_a:
                    max_a = r
                found += 1
        if found == 0:
            rows.append(full)
            starts.append(True)
        else:
            low = max(1, max_a - m)
            high = min(k, min_a + m)
            if low > high:
                rows.append(0)
            else:
                rows.append(((1 << (high - low + 1)) - 1) << (low - 1))
            starts.append(False)
    return rows, starts, checks


# m=1 is the main benchmark (the parameter used by Theorems B and C).
# m=0 and m=2 are smaller control groups.
CASES = [(1, k) for k in (8, 16, 32, 64, 128)]
CASES += [(m, k) for m in (0, 2) for k in (8, 16, 32, 64)]


def median_seconds(call, repeats: int):
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        call()
        times.append(time.perf_counter() - start)
    return statistics.median(times)


def run_case(m: int, k: int, n_max: int, repeats: int):
    state_rows, state_starts, state_checks = state_by_state(
        k, m, n_max, count=True
    )
    int_rows, int_starts, int_checks = interval_solver(
        k, m, n_max, count=True
    )
    event_rows, event_starts = fast_interval_solver(k, m, n_max)
    assert state_rows == int_rows == event_rows, ("row mismatch", m, k)
    assert state_starts == int_starts == event_starts, ("start mismatch", m, k)

    state_time = median_seconds(
        lambda: state_by_state(k, m, n_max, count=False), repeats
    )
    int_time = median_seconds(
        lambda: interval_solver(k, m, n_max, count=False), repeats
    )
    event_time = median_seconds(
        lambda: fast_interval_solver(k, m, n_max), repeats
    )

    return {
        "m": m,
        "k": k,
        "N": n_max,
        "state_checks": state_checks,
        "interval_checks": int_checks,
        "check_ratio": round(state_checks / int_checks, 2),
        "state_ms": round(state_time * 1000, 3),
        "interval_ms": round(int_time * 1000, 3),
        "event_ms": round(event_time * 1000, 3),
        "speedup_interval_vs_state": round(state_time / int_time, 2),
        "speedup_event_vs_state": round(state_time / event_time, 2),
        "solvers_agree": "PASS",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=2000,
                        help="largest heap size N (default 2000)")
    parser.add_argument("--repeats", type=int, default=3,
                        help="timing repetitions per solver (default 3)")
    parser.add_argument("--out", type=Path,
                        default=Path(__file__).resolve().parent
                        / "benchmarks" / "interval_benchmark.csv")
    args = parser.parse_args()
    if args.n < 128 or args.repeats < 1:
        parser.error("Require --n >= 128 and --repeats >= 1")

    rows = []
    for m, k in CASES:
        record = run_case(m, k, args.n, args.repeats)
        rows.append(record)
        print(
            f"m={m} k={k:3d}  checks: state={record['state_checks']:>10,d} "
            f"interval={record['interval_checks']:>8,d} "
            f"ratio={record['check_ratio']:6.2f}  "
            f"time(ms): state={record['state_ms']:9.3f} "
            f"interval={record['interval_ms']:8.3f} "
            f"event={record['event_ms']:7.3f}  "
            f"speedup={record['speedup_interval_vs_state']:6.2f}x "
            f"(event {record['speedup_event_vs_state']:7.2f}x)",
            flush=True,
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print()
    print(f"PASS: all solvers agree on all {len(rows)} cases.")
    print(f"Wrote {args.out}")
    print("Operation counts are deterministic.  Times are machine-dependent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
