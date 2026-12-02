"""Verify two global lower-layer gluings on every subset of the 14-mark template."""
import gzip
from itertools import combinations, product
from math import isqrt
from pathlib import Path
from check_prime_selector_five_runs import blocks
from check_lev_parity_repair import least_rotation
from seven_selector import choose as seven
from universal_eight import make_selector

BASE=4721
TOP=(0,470,705,940,1733,1880,2211,2820,3183,3466,3697,4422,4679,4700)
HERE=Path(__file__).resolve().parent


def records():
    out=[]
    for k in range(1,len(TOP)+1):
        for indices in combinations(range(len(TOP)),k):
            s=tuple(TOP[j] for j in indices)
            key,i=least_rotation(s,BASE)
            out.append((indices,key,i))
    return out


def chamber_check(m,y,rows,assignments):
    h=BASE
    assert len(y)==len(TOP)
    for i,x in enumerate(y):
        for j,z in enumerate(y):
            assert abs(((z-x)%m)*h-((TOP[j]-TOP[i])%h)*m)*128<m
            assert (z-x)%m%2==(TOP[j]-TOP[i])%h%2
    winners=[{},{}]
    pinned=[set(),set()]
    changed_eight=set()
    checked=0
    eight=make_selector()
    for indices,key,i in rows:
        s=tuple(y[j] for j in indices)
        k=len(s)
        nb=len(blocks(m,s))
        for z in range(2):
            w=s[(i+assignments[z][key])%k]
            if z==0 and (k<=7 or nb<=5):
                assert w==seven(m,s)
                pinned[z].add(key)
            if z==1 and (k<=7 or nb<=3):
                assert w==eight(m,s)
                pinned[z].add(key)
            if z==1 and k==8 and w!=eight(m,s):
                changed_eight.add(key)
            winners[z][indices]=w
            if k==1:
                continue
            for j,x in enumerate(s):
                if x!=w:
                    pred=winners[z][indices[:j]+indices[j+1:]]
                    assert ((w-x)%m)%2==((pred-x)%m)%2
                    checked+=1
    assert list(map(len,pinned))==[12978,10332]
    print('m',m,'fixed seven/eight lower classes',*[len(a) for a in pinned],
          'changed eight choices',len(changed_eight),'physical deletions',checked)


def short_arc():
    eight=make_selector()
    m=1009
    counts={}
    for k in range(1,9):
        last=0
        for pat in product((2,3),repeat=k-1):
            s=[0]
            for gap in pat:
                s.append(s[-1]+gap)
            w=eight(m,tuple(s))
            if k<=7:
                assert w==0
            elif w:
                assert w==s[-1]
                last+=1
        counts[k]=last
    assert counts[8]==16
    print('all 127 nonempty patterns through seven choose first; 16/128 eight patterns rechoose')


if __name__=='__main__':
    rows=records()
    keys=sorted({k for _,k,_ in rows},key=lambda w:(len(w),w))
    assert len(keys)==16353
    rankpath=HERE.parent/'certificates'/'anchored-high14.ranks.gz'
    stream=gzip.decompress(rankpath.read_bytes())
    assert len(stream)==2*len(keys)
    assignments=[dict(zip(keys,stream[i*len(keys):(i+1)*len(keys)])) for i in (0,1)]
    assert all(r<len(k) for a in assignments for k,r in a.items())
    assert max(sum(15*128*((z-x)%BASE)<128*BASE+15 for z in TOP) for x in TOP)==4
    chamber_check(BASE,TOP,rows,assignments)
    # Two actual nearby top masks at a distinct prime share thirteen slots.
    m=next(n for n in range(8000003,8100000,2) if all(n%p for p in range(2,isqrt(n)+1)))
    pert=tuple(2*((m*x//BASE-(x%2))//2)+(x%2) for x in TOP)
    chamber_check(m,pert,rows,assignments)
    shifted=list(pert)
    shifted[5]+=2
    chamber_check(m,tuple(shifted),rows,assignments)
    short_arc()

