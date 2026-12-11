#!/usr/bin/env python3
"""Finite parameter-label check for the RUTCOR 2012 m=1 examples.

The report uses k-1 in its main game definition. Its later m=1 empirical
P_k examples match a largest-removal-k recurrence over tested prefixes.
We report the ambiguity without asserting which convention the author intended.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import json
from pathlib import Path
from independent_b_audit import interval_solver

ROOT=Path(__file__).resolve().parents[1]
known={
    56:[0,57,183,240,297,371,428,485],
    57:[0,58,187,245,303,361,490,548],
    58:[0,86,145,204,290,349,408,494],
    59:[0,86,146,206,292,352,412,498],
}
for k, initial in known.items():
    q,starts=interval_solver(k,1,500)
    actual=[n for n,x in enumerate(starts) if x]
    expected=[n for n in initial if n<=500]
    assert actual==expected,(k,actual,expected)
_,st57=interval_solver(57,1,419)
assert not st57[419]  # Counterexample to extrapolating the report's 361-period observation.
q,st=interval_solver(57,1,419)
assert 29 in q[390]
assert {r for r in range(1,58) if r in q[419-r]}=={29}
assert known[56][1] != known[57][1] and known[57][1] != known[58][1]
result={
    'status':'PASS', 'scope':'finite prefixes of D(k,1) for k=56..59, max removal r<=k',
    'exact_first_losing_starts':known, 'RUTCOR_2012_rule_label_note':'Main text allows r<=k-1; later table labels P_k agree with the r<=k program in these finite samples.',
    'k57_n419':'WINNING via removal 29',
    'limitation':'Cannot determine report author intent or prove infinite period from these samples.'
}
p=ROOT/'artifacts'/'phase6'/'prior_art_parameter_check.json';p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(json.dumps(result,indent=2)+'\n')
print('PASS: four indexed samples and k=57 first printed-period counterexample')
