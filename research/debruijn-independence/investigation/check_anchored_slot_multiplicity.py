"""Check contextual overlap and physical deletions after cloning all 14 slots."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
import gzip
import random
from check_anchored_high14 import BASE, HERE, TOP, records
from check_lev_parity_repair import least_rotation
from check_prime_selector_five_runs import blocks
from universal_eight import make_selector


class Election:
    def __init__(self):
        keys=sorted({key for _,key,_ in records()},key=lambda w:(len(w),w))
        data=gzip.decompress((HERE.parent/'certificates'/'anchored-high14.ranks.gz').read_bytes())
        self.ranks=dict(zip(keys,data[len(keys):]))
        self.low=make_selector()

    @lru_cache(maxsize=None)
    def slot(self,occupied):
        s=tuple(TOP[i] for i in occupied)
        w,start=least_rotation(s,BASE)
        return occupied[(start+self.ranks[w])%len(s)]

    def elect(self,m,marks):
        # The geometric embedding is supplied as (site, slot) pairs in the verifier.
        s=tuple(x for x,j in marks)
        occupied=tuple(sorted({j for x,j in marks}))
        winner=self.slot(occupied)
        cluster=tuple(x for x,j in marks if j==winner)
        if len(blocks(m,s))<=3:
            w=self.low(m,s)
            assert w in cluster
            return w
        cap=7-(len(s)-len(cluster))
        if cap<1:
            return cluster[0]
        reduced=tuple(x for x,j in marks if j!=winner or x in cluster[:cap])
        w=self.low(m,reduced)
        assert w in cluster
        return w


def overlap(election):
    scale=10007
    m=scale*BASE
    count=0
    for k in range(1,8):
        for slots in combinations_with_replacement(range(14),k):
            amounts=Counter()
            marks=[]
            for j in slots:
                marks.append((scale*TOP[j]+2*amounts[j],j))
                amounts[j]+=1
            occupied=tuple(sorted(amounts))
            s=tuple(x for x,j in marks)
            i=s.index(election.low(m,s))
            assert slots[i]==election.slot(occupied)
            count+=1
    assert count==116279
    print('contextual winners on all',count,'multisets of one through seven marks')


def direct(election):
    # At this prime, each parity-preserving macro-slot neighborhood is wide
    # enough for several different even spacings.
    m=4721000047
    rng=random.Random(4721)
    physical=tuple(2*((m*x//BASE-(x%2))//2)+(x%2) for x in TOP)
    checks=0
    max_size=max_blocks=0
    for z in range(1800):
        occ=rng.sample(range(14),rng.randint(1,14))
        marks=[]
        for j in sorted(occ):
            n=rng.randint(1,6) if z%3 else rng.randint(1,3)
            offsets=sorted(rng.sample(range(0,28),n))
            marks.extend((physical[j]+2*x,j) for x in offsets)
        marks=tuple(marks)
        max_size=max(max_size,len(marks))
        max_blocks=max(max_blocks,len(blocks(m,tuple(x for x,j in marks))))
        y=election.elect(m,marks)
        for i,(x,j) in enumerate(marks):
            if x==y:
                continue
            w=election.elect(m,marks[:i]+marks[i+1:])
            assert ((w-x)%m)%2==((y-x)%m)%2
            checks+=1
    print('multislot sample',checks,'physical nonwinner deletions; maximum size/odd gaps',max_size,max_blocks)


if __name__=='__main__':
    election=Election()
    overlap(election)
    direct(election)

