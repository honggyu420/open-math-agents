"""Exact induced graph counts for eight descents or five odd descent gaps."""
import argparse
from functools import lru_cache
from itertools import accumulate
from math import comb, gcd, prod

from check_whole_five_blocks import extended, grouped
from descent_search import necklaces
from universal_eight import make_selector


def gaps_coefficient(m, b, e):
    left = m-3*b-2*e
    if left < 0 or left % 2:
        return 0
    t = left//2
    return 2**b * sum(comb(e,j)*comb(2*(b+e)+t-j-1,t-j) for j in range(min(t,e)+1))


def graph_counts(n):
    m = n+1
    assert n >= 4 and n%2 == 0 and gcd(m,105) == 1
    full = 0
    for s in (1,3,5):
        t = (m-3*s)//2
        if t >= 0:
            rooted = 2**s * comb(t+s-1,s-1) * 3**t
            assert rooted % s == 0
            full += rooted//s
    t = (m-21)//2
    boundary = 128*sum((t-j+1)*comb(j+5,5)*3**j for j in range(t+1))
    c7, rem = divmod(gaps_coefficient(m,7,0), 7)
    assert rem == 0
    c8 = gaps_coefficient(m,7,1)
    full += c7 + c8
    boundary += -7*c7 - 6*c8 + 15*gaps_coefficient(m,7,2) + gaps_coefficient(m,9,0)
    vertex_twice = m*full + 2*boundary + 2
    looped_twice = (n//2)*full + boundary
    assert (vertex_twice | looped_twice) % 2 == 0
    return vertex_twice//2, 1+looped_twice//2, looped_twice//2


def physical(n):
    m = n+1
    low = make_selector()
    def partial(m,s):
        return low(m,s) if len(s)<=8 or len(grouped(m,s))<=3 else None
    elect = extended(partial)

    @lru_cache(maxsize=100000)
    def canonical(gaps):
        s = (0,*accumulate(gaps[:-1]))
        w = elect(m,s)
        return None if w is None else s.index(w)

    @lru_cache(maxsize=200000)
    def winner(s):
        gaps = tuple((y-x)%m or m for x,y in zip(s,s[1:]+s[:1]))
        j = min(range(len(s)),key=lambda i:gaps[i:]+gaps[:i])
        win = canonical(gaps[j:]+gaps[:j])
        return None if win is None else s[(j+win)%len(s)]

    @lru_cache(maxsize=200000)
    def inside(s):
        a = winner(s)
        if a is None:
            return None
        r = (a-1)%m
        if len(s)>1:
            b = winner(tuple(x for x in s if x!=a))
            if (b-a)%m%2==0:
                r = (a+1)%m
        return (m-2-r)%m%2

    for mask,p in necklaces(m):
        s = tuple(i for i in range(m) if mask>>i&1)
        if len(s)<2:
            continue
        cycle = []
        for j in range(p):
            q = tuple(sorted((x-j-1)%m for x in s if x not in (j,(j-1)%m)))
            cycle.append(inside(q))
        assert all((a,b)!=(1,1) for a,b in zip(cycle,cycle[1:]+cycle[:1]))
        if winner(s) is None:
            assert 2*cycle.count(1) == sum(x is not None for x in cycle)
        else:
            assert p == m and None not in cycle and cycle.count(1) == n//2

    vertices, simple = m, n//2+1
    def visit(s, start):
        nonlocal vertices,simple
        if s:
            z = inside(s)
            if z is not None:
                multiplicity = (s[0]+1)*(n-1-s[-1])*prod(y-x-1 for x,y in zip(s,s[1:]))
                vertices += multiplicity
                simple += multiplicity*z
        for j in range(start,n-1):
            visit(s+(j,),j+2)
    visit((),0)
    assert (vertices,simple,simple-1) == graph_counts(n)
    print('direct cycles and linear multiplicities', n, vertices, simple, simple-1, flush=True)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--physical', nargs='*', type=int, default=[22,28])
    args = parser.parse_args()
    for n in (22,28,40,66,100):
        print('formula',n,*graph_counts(n),flush=True)
    for n in args.physical:
        physical(n)
