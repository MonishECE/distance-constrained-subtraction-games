"""Independently reproduce *first* adjacent counterexamples from theorem_C.tex.

Source expectation values are hypotheses tested using the event-based game solver,
not derived from repository certificate CSVs.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from independent_hierarchy_audit import event_solver

BOUNDARIES = [
 (54,41,42),(54,54,54),
 (86,57,58),(86,79,492),
 (214,169,170),(214,214,214),
 (342,233,234),(342,314,1314),
 (854,681,682),(854,854,854),
 (1366,937,938),(1366,1252,5238),
 (3414,2729,2730),(3414,3414,3414),
 (5462,3753,3754),(5462,5008,20942),
 (13654,10921,10922),(13654,13654,13654),
 (21846,15017,15018),(21846,20026,83746),
]

def main():
 for A,k,expected_n in BOUNDARIES:
    p=2*k+A+2
    _,starts=event_solver(k,1,expected_n)
    bad=next((n for n in range(expected_n+1)
              if bool(starts[n])!=(n%p in (0,A,k+A+1))),None)
    assert bad==expected_n,(A,k,'expected',expected_n,'actual',bad)
    print(f'PASS A={A:>5} k={k:>5}, first failure n={bad}',flush=True)
 print(f'PASS: {len(BOUNDARIES)} independent adjacent-template falsifications')

if __name__=='__main__': main()
