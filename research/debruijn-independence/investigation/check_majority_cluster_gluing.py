"""Check all sharp three-block necklaces from each inversion-sum backbone code."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb

from check_primitive_decoration_obstruction import period, rotate


def invsign(x):
    return (-1)**sum(u>v for j,u in enumerate(x) for v in x[j+1:])


def codes(p):
    cs=defaultdict(set)
    hist=Counter()
    for bits in product('01',repeat=p):
        x=''.join(bits)
        j=sum(invsign(rotate(x,k)) for k in range(p))
        hist[abs(j)]+=1
        if abs(j)>1:
            cs[x.count('1')%3,j>0].add(x)
    expected=Counter()
    for k in range(p):
        expected[abs(p-2*k)] += 2*comb(p-1,k)
    assert hist==expected
    for code in cs.values():
        for x in code:
            assert all(rotate(x,i) in code for i in range(p))
            for i in range(p):
                y=list(x)
                y[i]='0' if y[i]=='1' else '1'
                assert ''.join(y) not in code
                j=(i+1)%p
                y[j]='0' if y[j]=='1' else '1'
                assert ''.join(y) not in code
    return cs


def build(p,code,simple):
    m=3*p
    decisions={}
    def pin(circle, flags, d):
        for i in range(d):
            w=int(rotate(circle,i)[1:],2)
            assert decisions.setdefault(w,flags[i])==flags[i]
    count=0
    for M in sorted(code):
        x=M*3
        d=period(M)
        o=min(range(d),key=lambda j:rotate(M,j))
        base=[simple if d==1 else (i-o)%d%2 for i in range(m)]
        pin(x,base,d)
        for w in range(1,p):
            for middle in product((0,1),repeat=max(0,w-2)):
                sites=[0] if w==1 else [0]+[j+1 for j,b in enumerate(middle) if b]+[w-1]
                flags=base[:]
                for f in reversed(sites):
                    old=flags[f]
                    flags=[(j-(f-1))%m%2 for j in range(m)]
                    flags[f],flags[(f-1)%m]=old,1-old
                c=''.join(('0' if v=='1' else '1') if i in sites else v for i,v in enumerate(x))
                assert period(c)==m and sum(flags)==(m-1)//2
                hole=next(i for i in range(m) if flags[i]==flags[(i+1)%m]==0)
                assert 0 not in {(hole+p+j)%m for j in range(1,p)}
                pin(c,flags,m)
                count+=1
    chosen={w for w,v in decisions.items() if v}
    for w in chosen:
        for v in ((2*w)%(2**(m-1)),(2*w+1)%(2**(m-1))):
            assert (simple and v==w) or v not in chosen
    assert count==len(code)*2**(p-2)
    return count,len(chosen)


if __name__=='__main__':
    for p in (3,5,7):
        cs=codes(p)
        for simple in (0,1):
            for code in cs.values():
                build(p,code,simple)
            build(p,{'0'*p,'1'*p},simple)
        top=max(cs.values(), key=len)
        print(f'p={p}: all classes checked; largest contains {len(top)}/{2**p} backbones '
              f'and {build(p,top,False)[0]} jointly sharp affected necklaces.')
