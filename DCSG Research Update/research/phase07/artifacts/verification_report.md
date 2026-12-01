# Actual independent test log (2026-11-19)

Python 3.13.5 on Linux-6.18.57-x86_64-with-glibc2.41

## python tests/independent_b_audit.py — PASS (0.965 seconds)

```text
small independent direct/interval cross-checks: 72
Theorem B finite window+bridge checks: 21
first adjacent-template mismatches: {57: 58, 79: 492}
PASS; independent finite checks, not a new parameter-uniform proof
```

## python tests/independent_hierarchy_audit.py --extended — PASS (1.377 seconds)

```text
Independent small cross-checks: 72
PASS j=3 type=0 {'k': 11, 'A': 14, 'p': 38, 't': 17, 'bridge': 65, 'seconds': 0.0}
PASS j=3 type=1 {'k': 17, 'A': 22, 'p': 58, 't': 15, 'bridge': 89, 'seconds': 0.0}
PASS j=5 type=0 {'k': 42, 'A': 54, 'p': 140, 't': 111, 'bridge': 292, 'seconds': 0.0}
PASS j=5 type=0 {'k': 53, 'A': 54, 'p': 162, 't': 0, 'bridge': 214, 'seconds': 0.0}
PASS j=5 type=1 {'k': 58, 'A': 86, 'p': 204, 't': 58, 'bridge': 319, 'seconds': 0.0}
PASS j=5 type=1 {'k': 78, 'A': 86, 'p': 244, 't': 0, 'bridge': 321, 'seconds': 0.001}
PASS j=7 type=0 {'k': 170, 'A': 214, 'p': 556, 't': 444, 'bridge': 1169, 'seconds': 0.001}
PASS j=7 type=0 {'k': 213, 'A': 214, 'p': 642, 't': 0, 'bridge': 854, 'seconds': 0.001}
PASS j=7 type=1 {'k': 234, 'A': 342, 'p': 812, 't': 234, 'bridge': 1279, 'seconds': 0.002}
PASS j=7 type=1 {'k': 313, 'A': 342, 'p': 970, 't': 0, 'bridge': 1282, 'seconds': 0.002}
PASS j=9 type=0 {'k': 682, 'A': 854, 'p': 2220, 't': 1361, 'bridge': 4262, 'seconds': 0.007}
PASS j=9 type=0 {'k': 853, 'A': 854, 'p': 2562, 't': 0, 'bridge': 3414, 'seconds': 0.006}
PASS j=9 type=1 {'k': 938, 'A': 1366, 'p': 3244, 't': 938, 'bridge': 5119, 'seconds': 0.008}
PASS j=9 type=1 {'k': 1251, 'A': 1366, 'p': 3870, 't': 0, 'bridge': 5120, 'seconds': 0.009}
PASS j=11 type=0 {'k': 2730, 'A': 3414, 'p': 8876, 't': 5457, 'bridge': 17062, 'seconds': 0.026}
PASS j=11 type=0 {'k': 3413, 'A': 3414, 'p': 10242, 't': 0, 'bridge': 13654, 'seconds': 0.024}
PASS j=11 type=1 {'k': 3754, 'A': 5462, 'p': 12972, 't': 3754, 'bridge': 20479, 'seconds': 0.033}
PASS j=11 type=1 {'k': 5007, 'A': 5462, 'p': 15478, 't': 0, 'bridge': 20484, 'seconds': 0.037}
PASS j=13 type=0 {'k': 10922, 'A': 13654, 'p': 35500, 't': 21841, 'bridge': 68262, 'seconds': 0.086}
PASS j=13 type=0 {'k': 13653, 'A': 13654, 'p': 40962, 't': 0, 'bridge': 54614, 'seconds': 0.092}
PASS j=13 type=1 {'k': 15018, 'A': 21846, 'p': 51884, 't': 15018, 'bridge': 81919, 'seconds': 0.121}
PASS j=13 type=1 {'k': 20025, 'A': 21846, 'p': 61898, 't': 0, 'bridge': 81922, 'seconds': 0.141}
PASS; exact independent certified sampled pairs: 22
NOTE: not an independent audit of ALL 10,323 published certificate records.
```

## python tests/independent_boundary_audit.py — PASS (0.712 seconds)

```text
PASS A=   54 k=   41, first failure n=42
PASS A=   54 k=   54, first failure n=54
PASS A=   86 k=   57, first failure n=58
PASS A=   86 k=   79, first failure n=492
PASS A=  214 k=  169, first failure n=170
PASS A=  214 k=  214, first failure n=214
PASS A=  342 k=  233, first failure n=234
PASS A=  342 k=  314, first failure n=1314
PASS A=  854 k=  681, first failure n=682
PASS A=  854 k=  854, first failure n=854
PASS A= 1366 k=  937, first failure n=938
PASS A= 1366 k= 1252, first failure n=5238
PASS A= 3414 k= 2729, first failure n=2730
PASS A= 3414 k= 3414, first failure n=3414
PASS A= 5462 k= 3753, first failure n=3754
PASS A= 5462 k= 5008, first failure n=20942
PASS A=13654 k=10921, first failure n=10922
PASS A=13654 k=13654, first failure n=13654
PASS A=21846 k=15017, first failure n=15018
PASS A=21846 k=20026, first failure n=83746
PASS: 20 independent adjacent-template falsifications
```

## python tests/independent_universal_audit.py — PASS (0.637 seconds)

```text
universal recurrence and run checks: (3000, 12)
no-next-move family parameter checks: 12
PASS: independent tests, not a new symbolic proof
```

## python figures/generate_figures.py — PASS (1.84 seconds)

```text
Generated six figures into /mnt/data/dcsg_revision_2026-11-19/figures
```

## Limits

Original repository full verification was not run. The 10,323 source certificates were not individually regenerated; both endpoints of all 12 intervals and 20 adjacent counterexamples were independently checked. The upper-endpoint formula is open.
