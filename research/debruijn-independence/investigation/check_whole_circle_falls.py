"""Whole-circle cut domains and the isolated odd-cycle completion test."""
from collections import Counter
from itertools import product
from random import Random

from check_contextual_seven import contextual_low
from check_whole_five_blocks import grouped, whole


def independent(bits):
    return all(not (v and w) for v,w in zip(bits, bits[1:]+bits[:1]))


def cycle_test(k):
    target=k//2
    maximal=[v for v in product((0,1),repeat=k) if sum(v)==target and independent(v)]
    counts=Counter()
    for f in product((0,1),repeat=k):
        if not independent(f):
            continue
        forced={x+j:1-j for x,v in enumerate(f) if v for j in (0,1)}
        forced={x%k:v for x,v in forced.items()}
        # Directly test every upper leader and both exempt bits.
        rows=[]
        for i in range(k):
            for free in (0,1):
                row=[free if j==i else (i-j)%k%2 for j in range(k)]
                if all(row[j]==v for j,v in forced.items()):
                    rows.append(row)
        exists=any(all(not a or b for a,b in zip(f,v)) for v in maximal)
        sites=[i for i,v in enumerate(f) if v]
        odd=sum(((y-x)%k or k)%2 for x,y in zip(sites,sites[1:]+sites[:1]))
        assert bool(rows)==exists==(not sites or odd==1)
        counts[exists]+=1
    assert counts[True] == 1+k*2**(target-1)
    return counts


def physical(m,s):
    runs=grouped(m,s)
    n=len(runs)
    assert n==7
    def erase(*atoms):
        return tuple(x for x in s if all(x not in runs[j%7] for j in atoms))
    def atom_of(site):
        return next(i for i,g in enumerate(runs) if site in g)
    def projected(marks):
        gs=grouped(m,marks)
        if len(gs)<=3:
            return atom_of(contextual_low(m,marks))
        group,_=whole(m,marks)
        idx={atom_of(x) for x in group}
        assert len(idx)==1
        return next(iter(idx))
    u=[]
    for j,c in enumerate(runs):
        k=projected(erase(j,j+1))
        u.append((runs[k][0]-c[0])%m%2)
    assert independent(u)
    possible=[]
    for j,c in enumerate(runs):
        others=[i for i in range(n) if i!=j]
        lower=[projected(erase(j,i)) for i in others]
        oracle=[a for a in others if all(a==i or
                (runs[a][0]-runs[i][0])%m%2 == (runs[b][0]-runs[i][0])%m%2
                for i,b in zip(others,lower))]
        abstract={(runs[i][0]-c[0])%m%2 for i in oracle}
        expected={0,1} if u[j-1]==u[j]==0 else {u[j]}
        assert abstract==expected
        marks=erase(j)
        winning,votes=whole(m,marks)
        physical_sides={(x-c[0])%m%2 for x in winning}
        if len(physical_sides)>1:
            gs=grouped(m,marks)
            side=votes[gs.index(winning)]
            if side==0:
                keep=runs[(j-1)%n]
                smaller=erase(j,j+1)
                physical_sides={1}
                if whole(m,smaller)[0][0] in keep:
                    physical_sides.add(0)
            else:
                keep=runs[(j+1)%n]
                smaller=erase(j-1,j)
                physical_sides={0}
                if whole(m,smaller)[0][0] in keep:
                    physical_sides.add(1)
        assert abstract==physical_sides
        possible.append(abstract)
    tops=[i for i in range(n) if all(i==j or (i-j)%n%2 in bits for j,bits in enumerate(possible))]
    assert tops
    return sum(u),len(tops)


if __name__=='__main__':
    for k in (3,5,7,9,11,13):
        r=cycle_test(k)
        print('cycle length',k,'extendible and obstructed forced sets',r[True],r[False],flush=True)
    rng=Random(271989)
    m=100000003
    counts=Counter()
    for trial in range(1600):
        cuts=[0,*sorted(rng.sample(range(1000,m-1000),6)),m]
        marks=[]
        for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
            marks.extend(2*x+i%2 for x in sorted(rng.sample(range(a//2+1,b//2-1),rng.randint(1,5))))
        s=tuple(sorted(marks))
        counts[physical(m,s)]+=1
    print('seven-block physical cut and candidate checks',sum(counts.values()), sorted(counts.items()),flush=True)
