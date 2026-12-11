"""Independent, additive certificate check for selected parameter regimes.

Design: event-driven propagation of potential P-reaching removals (target heaps)
using interval row endpoints. It does not import any repository solver or
load published certificates. Exact integer math only; no probabilistic proof:
any rolling-hash collision is ruled out by comparing the whole candidate window.

Run from anywhere:
    python tests/independent_hierarchy_audit.py --quick
    python tests/independent_hierarchy_audit.py --extended
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import argparse
from time import perf_counter

# Certified parameter intervals reported by theorem_C.tex; treated as hypotheses
# for fresh verification, NOT assumed from the original CSV.
REGIMES = [
    (3,0,14,11,11), (3,1,22,17,17),
    (5,0,54,42,53), (5,1,86,58,78),
    (7,0,214,170,213), (7,1,342,234,313),
    (9,0,854,682,853), (9,1,1366,938,1251),
    (11,0,3414,2730,3413), (11,1,5462,3754,5007),
    (13,0,13654,10922,13653), (13,1,21846,15018,20025),
]


def event_solver(k: int, m: int, upto: int):
    """Return P-row encodings and losing-first flags for n in [0,upto].

    Encoding: full=-1, empty=0, interval [lo,hi]=1+(lo-1)*k+hi.
    Each r in Q_n registers an event at n+r, because r belongs to A_{n+r}.
    """
    if k < 1 or m < 0 or upto < 0:
        raise ValueError('k>=1, m>=0, upto>=0 required')
    count = [0] * (upto + 1)
    min_r = [0] * (upto + 1)
    max_r = [0] * (upto + 1)
    codes = [0] * (upto + 1)
    losing_starts = bytearray(upto + 1)
    for n in range(upto + 1):
        if count[n] == 0:
            losing_starts[n] = 1
            codes[n] = -1
            lo, hi = 1, k
        else:
            lo = max(1, max_r[n] - m)
            hi = min(k, min_r[n] + m)
            if lo > hi:
                codes[n] = 0
                continue
            codes[n] = -1 if lo == 1 and hi == k else 1 + (lo-1)*k + hi
        for r in range(lo, min(hi, upto - n) + 1):
            target = n + r
            if count[target] == 0:
                min_r[target] = max_r[target] = r
            else:
                if r < min_r[target]: min_r[target] = r
                if r > max_r[target]: max_r[target] = r
            count[target] += 1
    return codes, losing_starts


def find_window(codes, k, p):
    """Find any exact k-row equality displaced by p with start t<=2p."""
    max_t = 2*p
    if len(codes) < max_t + p + k:
        raise ValueError('Not enough rows to search')
    # Rolling polynomial hash is just a *candidate index*. Exact equality
    # checks the complete k-element windows before accepting any witness.
    mod = (1 << 61) - 1
    base = 911382323
    highpow = pow(base, k - 1, mod)
    h=0
    for v in codes[:k]:
        h = (h*base + v + 2) % mod
    hashes=[h]
    for t in range(1, max_t + p + 1):
        h = ((h-(codes[t-1]+2)*highpow)*base + codes[t+k-1]+2) % mod
        hashes.append(h)
    for t in range(max_t+1):
        if hashes[t] == hashes[t+p] and codes[t:t+k] == codes[t+p:t+p+k]:
            return t
    return None


def certify(k: int, A: int):
    p=2*k+A+2
    horizon=3*p+k+3
    start=perf_counter()
    codes, lost=event_solver(k, 1, horizon)
    t=find_window(codes,k,p)
    if t is None:
        raise AssertionError((k,A,'no repeated exact k-row window'))
    bridge=t+k+p-1
    if bridge > horizon:
        raise AssertionError((k,A,'bridge beyond computed horizon'))
    residues=(0,A,k+A+1)
    for n in range(bridge+1):
        actual=bool(lost[n])
        predicted=n%p in residues
        if actual!=predicted:
            raise AssertionError((k,A,'first incorrect n',n,actual,predicted))
    # Minimality: the nontrivial shift iff k=A-1, proven separately.
    return {'k':k,'A':A,'p':p,'t':t,'bridge':bridge,'seconds':round(perf_counter()-start,3)}


def small_crosscheck():
    # Deliberately different direct DP: no event scheduling.
    from independent_b_audit import direct_solver
    count=0
    for k in range(1,13):
        for m in range(0,6):
            rows,starts=direct_solver(k,m,90)
            encoded, flags=event_solver(k,m,90)
            for n, q in enumerate(rows):
                if len(q)==k: expect=-1
                elif not q: expect=0
                else:
                    expect=1+(min(q)-1)*k+max(q)
                assert encoded[n]==expect, ('row',k,m,n,encoded[n],expect)
                assert bool(flags[n])==starts[n], ('start',k,m,n)
            count+=1
    return count


def samples(extended):
    for j,typ,A,lo,hi in REGIMES:
        ks=[lo,hi] if extended else [lo]
        for k in sorted(set(ks)):
            yield j,typ,A,k


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--quick', action='store_true')
    ap.add_argument('--extended',action='store_true')
    args=ap.parse_args()
    print('Independent small cross-checks:',small_crosscheck(),flush=True)
    checked=[]
    for j,typ,A,k in samples(args.extended):
        rec=certify(k,A)
        checked.append(rec)
        print('PASS',f'j={j} type={typ}',rec,flush=True)
    print('PASS; exact independent certified sampled pairs:',len(checked),flush=True)
    print('NOTE: not an independent audit of ALL 10,323 published certificate records.')

if __name__=='__main__':
    main()
