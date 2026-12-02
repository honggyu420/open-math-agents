"""Compare complete H3 with the 791-deficit full order-32 certificate on four descents."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations, product
from math import comb, prod

from check_complete_three_blocks import member
from check_forest_order32_delta import HERE, CERTIFICATES, prior_membership
from check_tagged_three_blocks import layout


def descents(word):
    return tuple(j for j in range(31) if (word >> (30-j)) & 3 == 2)


def net_flips():
    archived = gzip.decompress((CERTIFICATES / 'descent-32-repair.txt.gz').read_bytes())
    flipped = {int(line,2) for line in archived.splitlines() if line.count(b'10')==4}
    compressed = (HERE / 'forest-order32-rephased-delta.bin.gz').read_bytes()
    assert sha256(compressed).hexdigest()=='d0f580fda7b522eef5f24fb3a0028323d7d696ab7427f2a2db828286ad7c8430'
    previous=-1
    gap=shift=count=0
    for b in gzip.decompress(compressed):
        gap |= (b&127)<<shift
        if b&128:
            shift+=7
            continue
        assert gap and (not shift or b)
        previous+=gap
        assert previous < 1<<32
        gap=shift=0
        count+=1
        mask=previous & ~(previous<<1) & 0xfffffffe
        if bin(mask).count('1')==4:
            flipped.symmetric_difference_update((previous,))
    assert not shift and count==3597562 and len(flipped)==87654
    return flipped


def packet_rule(s):
    """At omission 32, each eligible winning position contributes its parity."""
    description=layout(s,33)
    if description[0]==1:
        _,terminal,strict,weak=description
        if weak==strict:
            return strict%2, None
        contenders=(terminal,weak)
        value=lambda x: (weak if x==weak else strict)%2
    else:
        contenders=description[1]
        value=lambda x:x%2
    if len(contenders)==1:
        return value(contenders[0]),None
    visible=[x for x in contenders if x+9<32]
    valid=[x for x in visible if all(x+j not in s for j in (2,4,6,8))]
    available=valid or visible
    if len(available)<3 and len({value(x) for x in available})==1:
        return value(available[0]),None

    def varying(word):
        scores=[((word>>(22-x))&1023,x) for x in available]
        high=max(p for p,x in scores)
        tied=[x for p,x in scores if p==high]
        if len(tied)==1:
            return value(tied[0])
        # The arbitrary omitted letter is taken as zero.
        tag=lambda x: 0 if x+10==32 else (word>>(31-(x+10)%33))&1
        if len(tied)==2:
            a,b=tied
            if (b-a)%33!=11:
                a,b=b,a
            return value(b if tag(a) else a)
        return next((value(x) for i,x in enumerate(tied) if not tag(x) and tag(tied[i-1])),0)
    return None,varying


def decorations(s):
    """Choose each run of ones ending at a descent and the suffix of final ones."""
    previous=-2
    ranges=[]
    for x in s:
        ranges.append(tuple(((1<<q)-1)<<(31-x) for q in range(1,x-previous)))
        previous=x
    ranges.append(tuple((1<<q)-1 for q in range(31-s[-1])))
    for a,b,c,d,e in product(*ranges):
        yield a|b|c|d|e


def compare(check_all):
    fibonacci=[1,2]
    for _ in range(30):
        fibonacci.append(sum(fibonacci[-2:]))
    bitmap=gzip.decompress((CERTIFICATES / 'descent-32.bits.gz').read_bytes())
    def initial(s):
        rank=sum(fibonacci[j] for j in s)
        return (bitmap[rank//8]>>(rank%8))&1

    rules={}
    counts=Counter()
    constant_total=vary_total=0
    prior=prior_membership()
    prior_toggles={int(s,2) for s in gzip.decompress(
        (CERTIFICATES / 'descent-32-repair.txt.gz').read_bytes()).splitlines()}
    for s in combinations(range(31),4):
        if min(y-x for x,y in zip(s,s[1:]))<2:
            continue
        size=(s[0]+1)*(31-s[-1])*prod(y-x-1 for x,y in zip(s,s[1:]))
        fixed,fn=packet_rule(s)
        rules[s]=(fixed,fn)
        old=initial(s)
        first=next(decorations(s))
        assert old==prior(first,False)^(first in prior_toggles)
        if fn is None:
            counts[fixed,old]+=size
            constant_total+=size
            assert fixed==member(format(first,'032b'))
        else:
            selected=0
            for j,word in enumerate(decorations(s)):
                bit=fn(word)
                if check_all or j%101==0:
                    assert bit==member(format(word,'032b'))
                selected+=bit
            assert j+1==size
            counts[1,old]+=selected
            counts[0,old]+=size-selected
            vary_total+=size
    assert (len(rules),constant_total,vary_total)==(20475,36731476,1835624)
    assert sum(counts.values())==comb(33,9)
    for w in net_flips():
        s=descents(w)
        fixed,fn=rules[s]
        h=fixed if fn is None else fn(w)
        old=initial(s)
        assert h==member(format(w,'032b'))
        counts[h,old]-=1
        counts[h,1-old]+=1
    assert counts=={(0,0):16033077,(1,0):3643705,(0,1):3490273,(1,1):15400045}
    print('H3 and full-certificate memberships',sorted(counts.items()))
    print('four-descent disagreement',counts[1,0]+counts[0,1],'of',sum(counts.values()))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--direct-decoration-check',action='store_true',
                        help='also check every decoration-dependent bit using the reference word evaluator')
    compare(parser.parse_args().direct_decoration_check)
