"""Exhaust the local three-block phases and the forbidden-pair graph."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path

from check_primitive_decoration_obstruction import period, rotate


def oracle(x,p):
    m=3*p
    available = set()
    for a in range(p):
        y=rotate(x,a)
        s=[y[j:j+p] for j in range(0,m,p)]
        pref=[w[:-1] for w in s]
        for order in permutations(set(pref)):
            z=[order.index(w) for w in pref]
            for tie in (0,1):
                cs=[int(z[(j+1)%3]>z[(j+2)%3]) if z[(j+1)%3]!=z[(j+2)%3]
                    else int(s[(j+1)%3][-1])^tie for j in range(3)]
                for j in range(3):
                    if cs[j] == cs[(j+1)%3]:
                        b=(a+(j+1)*p-1)%m
                        available.update(((b-1)%m,b,(b+1)%m))
    return available


def bad(x,i,p):
    y=rotate(x,i-p+1)
    a,b,c=y[:p],y[p:2*p],y[2*p:]
    return a==b and a!=c and a[-1]==c[-1]


def run(p):
    m=3*p
    excluded=Counter()
    simple_bad=0
    root=Path(__file__).resolve().parents[1]
    cert=(root/'certificates/binary-14.bits').read_bytes() if m==15 else None
    for bits in product('01',repeat=m):
        x=''.join(bits)
        if x!=min(rotate(x,i) for i in range(m)) or period(x)!=m:
            continue
        got = oracle(x,p)
        actual = {i for i in range(m) if bad(x,i,p)}
        assert actual == set(range(m))-got
        excluded[len(actual)] += 1
        if cert is not None:
            words=[int(rotate(x,i)[1:],2) for i in range(m)]
            flags=[cert[w//8]>>(w%8)&1 for w in words]
            holes=[i for i in range(m) if flags[i]==flags[(i+1)%m]==0]
            assert len(holes)==1
            simple_bad += holes[0] in actual
    assert not simple_bad
    total=sum(k*v for k,v in excluded.items())
    assert total==2**(2*p-1)-2**p
    edges={}
    pred={}
    for A in product('01',repeat=p):
        a=''.join(A)
        for C in product('01',repeat=p-1):
            c=''.join(C)+a[-1]
            if a==c:continue
            v=a+c+a[:-1]
            w=a[1:]+c+a
            assert v not in edges and w not in pred
            edges[v]=w;pred[w]=v
    expected={p-1:2**p}
    expected.update({k:2**(2*p-k-2) for k in range(1,p-1)})
    assert all(excluded[k]==v for k,v in expected.items())
    chosen=set()
    seen=set()
    for bits in product('01',repeat=2*p):
        z=''.join(bits)
        if z in seen:continue
        orb=[rotate(z,j) for j in range(period(z))]
        seen.update(orb)
        if len(orb)%2==0:
            chosen.update(w+w[:p-1] for w in orb[::2])
    for w in chosen:
        assert all(w[1:]+b not in chosen for b in '01')
    assert all((w in chosen)!=(v in chosen) for w,v in edges.items())
    steps=0
    for v in edges.keys()-pred.keys():
        anchor=None
        length=0
        while v in edges:
            a,c=v[:p],v[p:2*p]
            circle=a+a+c
            if anchor is None:anchor=circle
            assert circle==rotate(anchor,length)
            v=edges[v];length+=1
        assert length < p
        steps+=length
    assert steps==total
    print(f'p={p}: {total} forbidden anchored patterns, {len(edges.keys()-pred.keys())} paths; '
          f'full-period necklaces by forbidden-count {dict(sorted(excluded.items()))}.')


if __name__ == '__main__':
    for p in (3,5):
        run(p)
