"""Independently verify an exact theorem for D(k,1) at n=k+1.

Runs without the original repository or precomputed certificates.
This is a test of a separately proved statement, not its proof.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

from functools import lru_cache

BASE = [1,1,1,1,1,0,1,0,1,1]

@lru_cache(None)
def universal_alive(n: int) -> int:
    if n < 10:
        return BASE[n]
    t=n//2
    if n%2==0:
        return 1-universal_alive(t)
    return 1-max(universal_alive(t),universal_alive(t+1))


def predicted_row(k:int) -> tuple[int,...]:
    n=k+1
    t=n//2
    if n%2==0:
        potential = [t] if universal_alive(t) else []
    else:
        potential = ([t] if universal_alive(t+1) else [])+([t+1] if universal_alive(t) else [])
    return tuple(s for s in range(1,k+1) if all(abs(s-r)<=1 for r in potential))


def independent_interval_solver(k:int):
    """Second approach: use event arrays and no universal sequence."""
    upto=k+1
    min_reaching=[0]*(upto+1)
    max_reaching=[0]*(upto+1)
    Q=[None]*(upto+1)
    for n in range(upto+1):
        if not min_reaching[n]:
            lo,hi=1,k
        else:
            lo=max(1,max_reaching[n]-1)
            hi=min(k,min_reaching[n]+1)
        Q[n]=(lo,hi)
        for r in range(lo,min(hi,k,upto-n)+1):
            target=n+r
            if not min_reaching[target] or r<min_reaching[target]:
                min_reaching[target]=r
            if r>max_reaching[target]:
                max_reaching[target]=r
    lo,hi=Q[upto]
    return tuple(range(lo,hi+1)) if lo<=hi else ()


def direct_boolean_solver(k:int):
    """Third approach: use every previous move s and every legal reply r."""
    rows=[[False]*(k+1) for _ in range(k+2)]
    for s in range(1,k+1):
        rows[0][s]=True
    for n in range(1,k+2):
        for s in range(1,k+1):
            rows[n][s]=not any(
                abs(s-r)>1 and rows[n-r][r]
                for r in range(1,min(k,n)+1)
            )
    return tuple(s for s in range(1,k+1) if rows[k+1][s])


def main():
    for k in range(9,3001):
        pred=predicted_row(k)
        actual=independent_interval_solver(k)
        assert pred==actual, (k,pred,actual)
        if k<=35:
            assert direct_boolean_solver(k)==actual, k
    # Fast universal-value evaluator at very large indices, using direct integer recursion.
    # No finite-game simulation is claimed for these extra indices.
    for t in (10**5,10**7,10**9,10**12):
        assert universal_alive(t) in (0,1)
        assert universal_alive(t+1) in (0,1)
    A=21846
    def k_plus_one_is_losing(k):
        if k%2: return not universal_alive((k+1)//2)
        t=k//2
        return not universal_alive(t) and not universal_alive(t+1)
    rejected=[k for k in range(9,A-1) if k_plus_one_is_losing(k)]
    # A full row corresponds to a losing start when n=k+1.
    print('PASS: exact Q_(k+1) for 2992 values k=9..3000')
    print('PASS: independent direct-Boolean check for k=9..35')
    print('Example A=21846: forbidden first-heap candidates in k=9..A-2:',len(rejected))
    print('First 12 rejected k:',rejected[:12])

if __name__=='__main__':main()
