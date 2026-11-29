"""Check the lower-bound sets on the actual induced graphs and the cycle bounds."""
from itertools import combinations
from math import comb, pi, sin
import sys
from check_unit import cyclotomic, divmod_monic, rotations


def graph_check(chosen, n, simple):
    last = (1 << n) - 1
    for x in chosen:
        for y in ((2*x) & last, (2*x+1) & last):
            assert y not in chosen or (x == y and simple)


def words(length,k):
    for pos in combinations(range(length),k):
        yield tuple(int(i in pos) for i in range(length))


def get_colors(n,k):
    m=n+1
    epsilon=sin(pi/(2*m))
    weights=[(-1)**j*sin((j+.5)*pi/m) for j in range(1,m-1)]
    colors={}
    for t in range(max(0,k-2),min(k,n-1)+1):
        for u in words(n-1,t):
            scores=sum(b*w for b,w in zip(u,weights))+epsilon*(k-t)
            colors[u]=int(scores>1e-10)
    seen=set()
    necklace_count=0
    for w in words(m,k):
        if w in seen: continue
        orbit=rotations(w)
        seen.update(orbit)
        necklace_count+=1
        if not any(divmod_monic(list(w),cyclotomic(m))[1]):
            for i,v in enumerate(orbit):
                colors[v[1:-1]]=i%2
    return colors,necklace_count


def count_cut(n,colors,allowed_weights):
    chosen=set()
    for t in allowed_weights:
        for w in words(n,t):
            if colors[w[:-1]]==0 and colors[w[1:]]==1:
                chosen.add(int(''.join(map(str,w)),2))
    graph_check(chosen,n,False)
    return len(chosen)


def adjacent(n,k):
    colors,necklaces=get_colors(n,k)
    size=count_cut(n,colors,(k-1,k))
    assert 2*size==comb(n+1,k)-necklaces
    return size


def low_four(n):
    m=n+1
    low,_=get_colors(n,1)
    high,necklaces=get_colors(n,3)
    assert all(low[x]==high[x] for x in low.keys() & high.keys())
    size=count_cut(n,{**low,**high},range(4))
    assert necklaces==(comb(m,3)+(2*m//3 if m%3==0 else 0))//m
    assert 2*size==m-1+comb(m,3)-necklaces
    return size


if __name__ == '__main__':
    for n in map(int,sys.argv[1:]):
        assert 2<=n and n%2==0
        if n<=14:
            print(n, 'adjacent-layer maxima', [adjacent(n,k) for k in range(1,n+1)],flush=True)
        if n>=4:print(n, 'at most three ones', low_four(n),flush=True)
