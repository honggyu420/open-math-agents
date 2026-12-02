"""Check the four hereditary-cone repairs by distances on the actual circles."""
from functools import lru_cache
from pathlib import Path
import gzip
from check_smallest_pivot_chamber import PART, PATHS, pivot, rotate

HERE = Path(__file__).resolve().parent
CHAMBERS = [(7,5), (5,3), (7,3), (11,3)]


def check(a,b):
    m=20*a+3*b
    words=sorted({min(rotate(w,i) for i in range(17)) for line in PATHS for w in line})
    vectors={i*a+j*b:4*i+j for i in range(21) for j in range(4)}
    assert len(vectors)==84

    def sites(gaps):
        s=[0]
        for d in gaps[:-1]:
            s.append(s[-1]+d)
        return tuple(s)

    def gaps(s):
        if len(s)==1:
            return (m,)
        return tuple((y-x)%m for x,y in zip(s,rotate(s,1)))

    @lru_cache(None)
    def pure_root(g):
        labels=bytes(vectors[d] for d in g)
        return min((rotate(labels,i),i) for i in range(len(g)))

    def even_root(g):
        j=next(i for i,d in enumerate(g) if not d%2)
        return bytes(vectors[d] for d in rotate(g,j)),j

    def physical(key):
        return tuple((q//4)*a+(q%4)*b for q in key)

    pure=set()
    almost=set()
    top={}
    stack=[]
    for w in words:
        g=tuple(a*PART[x][0]+b*PART[x][1] for x in w)
        key,i=pure_root(g)
        stack.append(key)
        top[key]=((5 if w==words[0] else pivot(w))-i)%17
    while stack:
        key=stack.pop()
        if key in pure:
            continue
        pure.add(key)
        s=sites(physical(key))
        if len(s)==1:
            continue
        for j in range(len(s)):
            y=s[:j]+s[j+1:]
            g=gaps(y)
            child,idx=even_root(g)
            almost.add(child)
            for p in (idx,(idx+1)%len(y)):
                z=y[:p]+y[p+1:]
                lower,_=pure_root(gaps(z))
                if lower not in pure:
                    stack.append(lower)

    path=HERE.parent/'certificates'/('adaptive-cone-%s-%s.ranks.gz'%(a,b))
    data=gzip.decompress(path.read_bytes())
    pure_list=sorted(pure,key=lambda c:(len(c),c))
    almost_list=sorted(almost)
    assert len(pure_list)==14704 and len(almost_list)==76358
    assert len(data)==len(pure)+len(almost)
    ranks=dict(zip(pure_list,data))
    ends=dict(zip(almost_list,data[len(pure):]))
    count=0
    for key,t in ranks.items():
        g=physical(key)
        k=len(key)
        assert t<k
        scores=[sum((-1)**j*d for j,d in enumerate(rotate(g,i))) for i in range(k)]
        assert any(q==max(scores) and (t-i)%k%2==0 for i,q in enumerate(scores))
        if key in top:
            assert (t-top[key])%k%2==0
        if k==1:
            continue
        s=sites(g)
        for j in range(k):
            if j==t:
                continue
            y=s[:j]+s[j+1:]
            lower,idx=even_root(gaps(y))
            b1=ends[lower]
            assert b1 in (0,1)
            w=y[(idx+b1)%len(y)]
            assert ((s[t]-s[j])%m)%2 == ((w-s[j])%m)%2
            count+=1
    for key,bit in ends.items():
        s=sites(physical(key))
        t,j=bit,1-bit
        y=s[:j]+s[j+1:]
        lower,idx=pure_root(gaps(y))
        w=y[(idx+ranks[lower])%len(y)]
        assert ((s[t]-s[j])%m)%2 == ((w-s[j])%m)%2
        count+=1
    print('A=%d B=%d: %d pure, %d almost-pure, %d physical distance checks'%
          (a,b,len(pure),len(almost),count))


if __name__=='__main__':
    for a,b in CHAMBERS:
        check(a,b)

