"""Physically verify the parity repair on the sharp ceiling-halving obstructions."""
from itertools import combinations
from math import isqrt


def least_rotation(s,m):
    if len(s)==1:
        return (m,),0
    gaps=tuple((s[(i+1)%len(s)]-x)%m for i,x in enumerate(s))
    return min((gaps[i:]+gaps[:i],i) for i in range(len(s)))


def check(m,d=3,expected_odd_gaps=None):
    two=(m+1)&-(m+1)
    if d==3:
        assert (m+1)//two>=129
    h=(m+1)//2
    c=2*d*two
    end=c*h%m
    assert end==d*two and end%2==0
    L=(m-1).bit_length()
    chart=(0,)+tuple((m+(1<<i)-1)//(1<<i) for i in range(L,0,-1))
    full=sorted(c*x%m for x in chart)
    assert len(set(full))==L+1 and all((x+1)%m not in full for x in full)
    assert all(x%2==0 for x in full if x<=end)
    odd_gaps=sum(((y-x)%m)%2 for x,y in zip(full,full[1:]+full[:1]))
    if expected_odd_gaps is not None:
        assert odd_gaps==expected_odd_gaps
    local={}
    canonical={}
    checks=0
    changes=0
    for k in range(1,len(chart)+1):
        for q in combinations(chart,k):
            if q[0]!=0 or q[-1]!=h:
                t=q[0]
            elif any(c*x%m>end for x in q[1:-1]):
                t=0
            else:
                t=q[1]
            s=tuple(sorted(c*x%m for x in q))
            w=c*t%m
            key,i=least_rotation(s,m)
            rank=(s.index(w)-i)%k
            assert canonical.setdefault(key,rank)==rank
            local[s]=w
            if k==1:
                continue
            for j,x in enumerate(s):
                if x==w:
                    continue
                z=local[s[:j]+s[j+1:]]
                assert ((w-x)%m)%2==((z-x)%m)%2,(m,s,w,x,z)
                checks+=1
                changes+=w!=z
    interior=sum(0<x<end for x in full)
    assert changes==(L-interior)*2**interior-1
    assert checks==(L-1)*2**L+1
    print('m',m,'2-adic factor',two,'top marks',len(chart),
          'odd gaps',odd_gaps,'necklaces',len(canonical),'physical deletions',checks,'winner changes',changes)


if __name__=='__main__':
    for two in (2,4,8,16,32,64):
        m=next(two*t-1 for t in range(129,1000,2)
               if all((two*t-1)%q for q in range(2,isqrt(two*t-1)+1)))
        check(m)

