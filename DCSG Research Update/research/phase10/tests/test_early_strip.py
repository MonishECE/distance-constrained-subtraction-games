"""Exact near-cap full-state rows and starting outcomes at k+2...k+5.

Uses the recurrence only. No certificate tables are read.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')

import sys,json,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from game_solvers import event_solver,universal_bits


def row_range(k,lo,hi):
    return (1,k) if lo==1 and hi==k else (lo,hi)


def expected_two_three(k,a,b,c):
    t=(k+1)//2
    full=(1,k)
    if k%2:
        h2={(0,0):(1,2),(0,1):None,(1,0):(t,t+2),(1,1):(t,t+1)}[(a,b)]
        h3={(0,0):(1,2),(0,1):None,(1,0):full,(1,1):(t,t+2)}[(a,b)]
    else:
        h2={(0,0):(1,2),(0,1):(t,t+2),(1,0):full,(1,1):(t,t+2)}[(a,b)]
        h3={(0,0):(1,2),(0,1):None,(1,0):(1,2),(1,1):None}[(a,b)]
        # For even k, the next row depends only on b=r(t+1) and c=r(t+2).
        if b==0:
            h3=(1,2) if c==0 else None
        else:
            h3=(t+1,t+3) if c==0 else (t+1,t+2)
    return h2,h3


def main():
    start=time.monotonic()
    ks=range(13,3001)
    bits=universal_bits(1510)
    checks=0
    for k in ks:
        rows,lost=event_solver(k,k+5)
        t=(k+1)//2
        a,b,c=(bits[x] for x in (t,t+1,t+2))
        h2,h3=expected_two_three(k,a,b,c)
        assert rows[k+2]==h2,('Q k+2',k,rows[k+2],h2)
        assert rows[k+3]==h3,('Q k+3',k,rows[k+3],h3)
        expect={2:(k%2==0 and a==1 and b==0),
                3:(k%2==1 and a==1 and b==0),
                4:(k%2==0 and b==1 and c==0),
                5:(k%2==1 and a==1 and b==1 and c==0)}
        for h,v in expect.items():
            assert bool(lost[k+h])==bool(v),('outcome',k,h,a,b,c)
            checks+=1
    result={'checked_k':len(ks),'checked_starting_flags':checks,
            'checked_full_state_rows':2*len(ks),
            'independent_solver':'event recurrence; direct solver comparison in test_first_loss.py',
            'minimum_k':13,'maximum_k':3000,'seconds':round(time.monotonic()-start,2)}
    f=Path(__file__).resolve().parents[1]/'reports'/'short_strip_verification.json'
    f.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',result,flush=True)

if __name__=='__main__':main()
