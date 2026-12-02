"""Check the one-bit tie rule on all binary words, shifts, and boundary necklaces."""
from collections import Counter
from functools import lru_cache
from math import comb
from sys import argv
from check_one_gap_extension import descents
from check_prime_selector_three_runs import gaps


@lru_cache(None)
def layout(marks,m):
    gs = gaps(m,marks)
    s = sum(g%2 for g in gs)
    ends = tuple(a for a,g in zip(marks,gs) if g%2)
    if s==1:
        e = ends[0]
        dist = sorted(((a-e)%m or m,a) for a in marks)
        after = next(a for d,a in dist if d>m//3)
        maybe = next((a for d,a in dist if d==m//3),after)
        return s,e,after,maybe
    if s==3:
        line = (ends[0],ends[1],ends[2])
        scores = [x-j*(m//3) for j,x in enumerate(line)]
        top = tuple(x for x,sc in zip(line,scores) if sc==max(scores))
        return s,top
    return s,


def at(tape,marks,p,i):
    m = 3*p
    desc = layout(marks,m)
    def tag(x):
        return int(tape[(x+p-1)%m])
    if desc[0]==1:
        _,e,strong,weak = desc
        a = weak if tag(e) else strong
    elif desc[0]==3:
        top = desc[1]
        if len(top)==1:
            a = top[0]
        elif len(top)==2:
            a,b = top
            if (b-a)%m!=p:
                a,b=b,a
            if tag(a):
                a=b
        else:
            tags = [tag(a) for a in top]
            if min(tags)==max(tags):
                off = (i-top[0])%p
                if tags[0] and off<2:
                    return 1-off
                return off%2
            # A winner beats its successor and its predecessor.
            a = next(x for j,x in enumerate(top) if tags[j]==0 and tags[j-1]==1)
    else:
        return 0
    return 1-((a-i)%m)%2


def verify(p):
    m = 3*p
    n=m-1
    size=1<<n
    bits=bytearray(size)
    for x in range(size):
        w=format(x,f'0{n}b')
        marks=tuple(descents(w))
        if marks:
            bits[x]=at(w+'0',marks,p,m-1)
            assert bits[x]==at(w+'1',marks,p,m-1)
        else:
            bits[x]=w.count('1')%2==0
    for x,b in enumerate(bits):
        if b:
            for y in ((2*x)%size,(2*x+1)%size):
                assert y==x or not bits[y],(p,x,y)
    seen=bytearray(2*size)
    audit=Counter()
    for x in range(2*size):
        if seen[x]:
            continue
        orbit=[]
        y=x
        while not seen[y]:
            seen[y]=1
            orbit.append(y)
            y=(2*y)%(2*size)+(y>>n)
        if len(orbit)==1:
            continue
        tape=format(x,f'0{m}b')
        marks=tuple(descents(tape+tape[:1]))
        gs=gaps(m,marks)
        s=sum(g%2 for g in gs)
        total=sum(bits[z%size] for z in orbit)
        if s==1:
            assert total==len(orbit)//2
        elif s==3:
            ends=[t for t,g in zip(marks,gs) if g%2]
            tie=len({t%p for t in ends})==1 and len({tape[(t+p-1)%m] for t in ends})==1
            miss=int(tie and len(orbit)==m)
            assert total==len(orbit)//2-miss,(p,tape,gs)
            audit[miss]+=1
        elif s==5:
            for j,t in enumerate(marks):
                if t<len(orbit) and gs[j]%2 and gs[j-1]%2:
                    assert bits[orbit[t]%size]+bits[orbit[(t+1)%len(orbit)]%size]==1
    A=2*3**((p-3)//2)
    assert 3*audit[1]==A**3//4-A
    def coeff(k,degree):
        if degree<3*k or (degree-3*k)%2:
            return 0
        j=(degree-3*k)//2
        return 2**k*comb(j+k-1,k-1)*3**j
    boundary=sum((g-1)*coeff(4,m-g) for g in range(3,m,2))
    assert 6*(sum(bits)-1)==(n//2)*(3*coeff(1,m)+coeff(3,m))+3*boundary-A**3//4
    print(f'm={m} three-gap necklaces sharp={audit[0]} one short={audit[1]} H3 simple size={sum(bits)} upper bound={sum(bits)+audit[1]//2}',flush=True)
    layout.cache_clear()


if __name__=='__main__':
    for p in map(int,argv[1:] or ('3','5','7')):
        verify(p)
