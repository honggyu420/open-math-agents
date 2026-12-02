"""Directly enumerate upper rows on two 79-site completions sharing an endpoint."""
import gzip
from itertools import accumulate,product
from pathlib import Path
from check_multiscale_waves import quint_bit


def lower(m,w,table):
    def prior(v):
        b=quint_bit(m,v)
        return max(v)*3>m or not b,b
    active,bit=prior(w[1:-1])
    if active:
        return 1-bit
    if prior(w[:-2])[0] or prior(w[2:])[0]:
        return 0
    sites=(0,*accumulate(w))
    bins=[v//m for v in sorted((15*x for x in sites[1:]),key=lambda y:y%m)]
    if bins==[2,4,6,8,10]:
        return min(range(6),key=lambda j:7*sites[j]-j*m)%2
    index=0
    for b in bins:
        index=15*index+b
    return table[index]


def domain(g,table):
    m=sum(g)
    # The tested upper bit at ordinary word g[:7] shares its center with g[1:6].
    # This shift aligns lower and upper rows before applying the rise test.
    x=[lower(m,(g+g)[j+1:j+6],table) for j in range(9)]
    rows=[]
    for y in product(range(2),repeat=9):
        if sum(a==b for a,b in zip(y,y[1:]+y[:1]))!=1:
            continue
        if all(x[j] or not x[(j+1)%9] or (y[j] and not y[(j+1)%9]) for j in range(9)):
            rows.append(y)
    return x,rows


if __name__=='__main__':
    table=gzip.decompress(Path(__file__).with_name('nine-locally-extendible.bin.gz').read_bytes())
    word=(5,5,9,11,13,3,9)
    left,zero=domain(word+(15,9),table)
    right,one=domain(word+(17,7),table)
    assert left==[1,0,1,1,1,1,0,1,1] and right==[1,0,0,1,0,1,1,0,1]
    assert len(zero)==4 and len(one)==2
    assert {y[0] for y in zero}=={0} and {y[0] for y in one}=={1}
    print('m=79, shared seven-gap window. Four upper rows force 0; two force 1.')
