"""Two separate exact solvers for D(k,1).

This module uses no project certificate data and no third-party libraries.
Neither solver assumes that a proposed regime formula holds.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')



def event_solver(k: int, nmax: int):
    """Return (rows, starts). Rows encoded as (lo,hi), None if empty.

    Register r in Q_n at n+r. An event means that removing r reaches a
    losing state. This solver runs from left to right in increasing heap size.
    Full P-state row Q_0=[1,k].
    """
    if k < 1 or nmax < 0:
        raise ValueError("k>=1 and nmax>=0 required")
    low=[0]*(nmax+1)
    high=[0]*(nmax+1)
    count=[0]*(nmax+1)
    rows=[None]*(nmax+1)
    starts=bytearray(nmax+1)
    for n in range(nmax+1):
        if count[n]==0:
            lo,hi=1,k
            starts[n]=1
        else:
            lo=max(1,high[n]-1)
            hi=min(k,low[n]+1)
            if lo>hi:
                continue
        rows[n]=(lo,hi)
        for r in range(lo,min(hi,nmax-n)+1):
            dest=n+r
            if count[dest]==0:
                low[dest]=high[dest]=r
            else:
                if r<low[dest]: low[dest]=r
                if r>high[dest]: high[dest]=r
            count[dest]+=1
    return rows,starts


def direct_solver(k: int, nmax: int):
    """Reference solver using explicit sets and direct legal-move tests.

    This deliberately does not schedule events or use interval formulas.
    Use only with small parameters; it costs much more time and memory.
    """
    if k < 1 or nmax < 0:
        raise ValueError("k>=1 and nmax>=0 required")
    rows=[set(range(1,k+1))]
    starts=bytearray(nmax+1)
    starts[0]=1
    for n in range(1,nmax+1):
        reaching=[r for r in range(1,min(k,n)+1) if r in rows[n-r]]
        starts[n]=int(len(reaching)==0)
        rows.append({s for s in range(1,k+1)
                     if all(abs(s-r)<=1 for r in reaching)})
    return rows,starts


def universal_bits(nmax:int):
    """Universal binary recurrence, with explicit independently checked seed."""
    if nmax<0:raise ValueError('nmax must be nonnegative')
    bits=[1,1,1,1,1,0,1,0,1,1]
    if nmax<10:return bits[:nmax+1]
    for n in range(10,nmax+1):
        t=n//2
        v=1-bits[t] if n%2==0 else 1-max(bits[t],bits[t+1])
        bits.append(v)
    return bits


def run_formula(j:int,kind:int):
    """(c,a,L,A,kmin) for 3 universal one-run -> zero-run families.

    j is odd >=3. The result follows by substituting the established
    universal maximal-one-run starts and lengths.
    """
    if j<3 or j%2!=1 or kind not in (0,1,2):
        raise ValueError('j odd >=3, kind in {0,1,2}')
    x=1<<j
    if kind==0:
        A=(5*x+2)//3
        c=(2+2*x)//3
        L=(x-2)//6
        kmin=(4*x-2)//3
    elif kind==1:
        A=(8*x+2)//3
        c=(8+11*x)//12
        L=(5*x-4)//12
        kmin=(11*x-4)//6 if j>=5 else 15
    else:
        A=(11*x+2)//3
        c=(5*x+2)//3
        L=(x-2)//6
        kmin=(10*x-2)//3
    a=A//2
    assert 2*a==A and a-c==L
    assert kmin>=a and kmin>=2*c-2
    assert kmin+(kmin+1)//2>A
    return c,a,L,A,kmin


def candidate_kmin(c:int,a:int):
    """Minimal k meeting the uniform sufficient conditions, if any."""
    return next(k for k in range(max(a,2*c-2),2*a)
                if k+(k+1)//2>2*a)
