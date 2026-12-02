"""Check the analytical radius-one rule and replay the circumference-47 delayed seeds."""
from collections import Counter
from functools import cache
from itertools import accumulate, product
from pathlib import Path
import gzip

from check_skeleton_lift import records
from check_skeleton_bits import verify


def quint_bit(m, word):
    x,y,z=word
    if 3*y>m:
        return 1
    if 3*max(x,z)>m:
        return 0
    if 3*(x+y+z)<m:
        return 1
    sites=(0,x,x+y,x+y+z)
    return min(range(4),key=lambda i:5*sites[i]-i*m)%2


def rim(m, gaps, output):
    k=len(gaps)
    return [output((gaps+gaps)[i+1:i+k-1]) for i in range(k)]


def decode(bits):
    k=len(bits)
    defect=[i for i in range(k) if bits[i]==bits[(i+1)%k]]
    assert len(defect)==1, bits
    return (defect[0]+bits[defect[0]])%k


def chambers():
    classes=Counter()
    for bins in product(range(15),repeat=4):
        m=75
        xs=(0,*sorted(5*b+i+1 for i,b in enumerate(bins)))
        g=tuple((b-a)%m for a,b in zip(xs,xs[1:]+xs[:1]))
        decode(rim(m,g,lambda w:quint_bit(m,w)))
        classes[sum(3*d>m for d in g)]+=1
    assert classes=={0:6875,1:37500,2:6250}
    return dict(sorted(classes.items()))


def replay(m, filename):
    shapes=list(records(m))
    raw=gzip.decompress(Path(__file__).with_name(filename).read_bytes())
    keys=[g[1:] for g in shapes if not g[0]%2 and len(g)>=6]
    assert len(keys)==len(raw) and set(raw)=={0,1}
    births={w for w,v in zip(keys,raw) if v}
    @cache
    def state(w):
        if len(w)==1:
            reached=3*w[0]>m
            return reached,int(not reached)
        child,val=state(w[1:-1])
        if child:
            return True,1-val
        if state(w[:-2])[0] or state(w[2:])[0]:
            return True,0
        emit=not quint_bit(m,w) if len(w)==3 else w in births
        return emit,int(not emit)
    ranks=[]
    for g in shapes:
        if len(g)==1:
            ranks.append(0)
        elif g[0]%2:
            ranks.append(decode(rim(m,g,lambda w:state(w)[1])))
        else:
            ranks.append(state(g[1:])[1])
    assert all(state(w)[1]==quint_bit(m,w) for w in (g[1:] for g in shapes if not g[0]%2 and len(g)==4))
    return len(births),verify(m,bytes(ranks))


if __name__=='__main__':
    print('Rooted quint chambers by long-gap count',chambers())
    print('Higher births, verified pure, endpoint, and implication counts',replay(47,'multiscale-wave-47.bin.gz'))
