"""Evaluate the universal seven-odd-gap selector on physical circular descents."""
from functools import cache
from itertools import accumulate
from math import gcd
from pathlib import Path
from random import Random
import gzip

from check_multiscale_waves import decode,quint_bit,rim
from skeleton_lift import chooser

TABLE=gzip.decompress(Path(__file__).with_name('seven-wave-chambers.bin.gz').read_bytes())


def selector(m):
    if m%2==0 or gcd(m,105)!=1:
        raise ValueError('circumference must be odd and coprime to 105')
    @cache
    def state(w):
        if len(w)==1:
            flag=3*w[0]>m
            return flag,int(not flag)
        mid,bit=state(w[1:-1])
        if mid:
            return True,1-bit
        if state(w[:-2])[0] or state(w[2:])[0]:
            return True,0
        if len(w)==3:
            y=quint_bit(m,w)
        elif len(w)==5:
            sites=(0,*accumulate(w))
            parts=sorted(((15*q)%m,(15*q)//m) for q in sites[1:])
            bins=tuple(b for _,b in parts)
            if bins==(2,4,6,8,10):
                y=min(range(6),key=lambda j:7*sites[j]-j*m)%2
            else:
                key=0
                for b in bins:
                    key=15*key+b
                y=TABLE[key]
        else:
            # The only further needed almost-pure row has eight marks.
            assert len(w)==7
            y=1
        return not y,y
    def rank(g):
        if sum(x%2 for x in g)>7:
            raise ValueError('the selected mask has more than seven odd gaps')
        if len(g)==1:
            return 0
        if not g[0]%2:
            return state(g[1:])[1]
        return decode(rim(m,g,lambda w:state(w)[1]))
    return chooser(m,rank)


def test(m,draws=3000):
    f=selector(m);rng=Random(m);count=0;largest=0
    for _ in range(draws):
        binary=[rng.randrange(2) for _ in range(m)]
        # Subsample a random descent set to include masks of many cardinalities.
        step=rng.choice((1,1,2,3,4))
        s=tuple(i for i in range(m) if binary[i] and not binary[(i+1)%m] and rng.randrange(step)==0)
        if not s or sum(((b-a)%m or m)%2 for a,b in zip(s,s[1:]+s[:1]))>7:
            continue
        a=f(s);assert a in s
        shift=rng.randrange(m)
        assert f(tuple(sorted((x+shift)%m for x in s)))==(a+shift)%m
        for j in s:
            if j!=a:
                b=f(tuple(x for x in s if x!=j));assert (a-j)%m%2==(b-j)%m%2
        count+=1;largest=max(largest,len(s))
    return count,largest


if __name__=='__main__':
    for m in (23,29,47,101,121,149,221):
        print(m,test(m))
