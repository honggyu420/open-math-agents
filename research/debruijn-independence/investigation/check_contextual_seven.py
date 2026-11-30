"""A losing-block veto preserves every circle through seven total marks."""
from functools import lru_cache
from itertools import product
from check_prime_selector_five_table import choose_mask, choose_three
from check_prime_selector_five_runs import blocks
from seven_selector import choose as old

TARGETS=((9,4,9,5),(4,9,5,8))
BASES=[(0,*sorted(5*b+i+1 for i,b in enumerate(target))) for target in TARGETS]


def chamber(m, points):
    coordinates=[divmod(15*((x-points[0])%m),m) for x in points[1:]]
    return tuple(b for b,f in sorted(coordinates,key=lambda pair:pair[1]))


def children(s):
    return [s[:j]+s[j+1:] for j in range(len(s))]


def candidates(m, s, lower):
    return tuple(a for a in s if all(a==j or (a-j)%m%2==(b-j)%m%2 for j,b in zip(s,lower)))


@lru_cache(maxsize=200000)
def contextual_low(m,s):
    runs=blocks(m,s)
    if len(runs)!=3: return choose_mask(m,s)
    w=max(range(3),key=lambda i:3*runs[i][-1]-i*m)
    r=runs[w][-1]
    b=runs[(w+1)%3][-1]
    preceding=runs[(w-1)%3]
    if len(preceding)>1:
        c=preceding[-1]
        runs[w]=[x for x in runs[w] if x==r or not any(
            chamber(m,(x,r,b,y,c))in TARGETS for y in preceding[:-1])]
    return choose_three(m,runs)%m


@lru_cache(maxsize=200000)
def six_candidates(m,s):
    if len(blocks(m,s))!=5:
        return (contextual_low(m,s),)
    return candidates(m,s,[contextual_low(m,f) for f in children(s)])


@lru_cache(maxsize=200000)
def revised(m,s):
    if len(s)<=5 or len(blocks(m,s))<=3:
        return contextual_low(m,s)
    if len(s)==6:
        possible=six_candidates(m,s)
        former=old(m,s)
        if former in possible: return former
        new,=possible
        return new
    if len(s)==7:
        possible=candidates(m,s,[revised(m,f) for f in children(s)])
        if len(possible)==1: return possible[0]
        a,b=possible
        if (b-a)%m%2: a,b=b,a
        return b if 6*((b-a)%m)>m else a
    raise ValueError("this selector covers the seven-mark layer")


def normalized_grid(m, points, n):
    values=[divmod(15*x,m) for x in points]
    fractional_order=sorted(f for b,f in values)
    return tuple(n*b+fractional_order.index(f) for b,f in values)


def realize(grid,parity,n):
    """Nearest designated-parity integers preserve the surrogate's strict 15-grid chamber."""
    m=21001
    denominator=15*n
    points=tuple(2*((x*m-p*denominator+denominator)//(2*denominator))+p for x,p in zip(grid,parity))
    assert tuple(15*x//m for x in points)==tuple(x//n for x in grid)
    assert sorted(range(len(grid)),key=lambda j:grid[j]%n)==sorted(
        range(len(grid)),key=lambda j:(15*points[j])%m)
    return m,points


def audit_six():
    changed=total=0
    for BASE in BASES:
        for slot in (0,3):
            for pos in range(BASE[slot],BASE[slot+1]):
                grid=normalized_grid(150,tuple(sorted([2*x for x in BASE]+[2*pos+1])),6)
                parity=(0,1,0,1,0,0) if not slot else (0,0,1,0,1,0)
                m,s=realize(grid,parity,6)
                before=candidates(m,s,[choose_mask(m,f) for f in children(s)])
                after=six_candidates(m,s)
                if before!=after:
                    root=next(i for i in range(6) if (s[(i+1)%6]-s[i])%m%2==0)
                    order=s[root:]+s[:root]
                    assert before==(order[2],) and after==(order[4],)
                    changed+=1
                total+=1
    assert (total,changed)==(48,43)
    print(f"{changed} of {total} six chambers replace singleton leader index 2 by 4")


def audit_seven():
    seen=set()
    count=0
    for BASE in BASES:
        for u in range(75):
            raw=tuple(sorted([2*x for x in BASE]+[2*u+1]))
            first=raw.index(2*u+1)
            six=normalized_grid(150,raw,6)
            for v in range(90):
                raw7=tuple(sorted([2*x for x in six]+[2*v+1]))
                i2=raw7.index(2*v+1)
                i1=first+(first>=i2)
                grid=normalized_grid(180,raw7,7)
                for pu,pv in product(range(2),repeat=2):
                    original=iter((0,0,1,0,0))
                    parity=tuple(pu if i==i1 else pv if i==i2 else next(original) for i in range(7))
                    if (grid,parity) in seen: continue
                    seen.add((grid,parity))
                    changes=sum(a!=b for a,b in zip(parity,parity[1:]))+(parity[-1]==parity[0])
                    if changes!=5: continue
                    m,s=realize(grid,parity,7)
                    # Give all six-point five-block children their FULL permitted domain,
                    # with no correlation assumed between different deletion choices.
                    forecasts=[{(b-j)%m%2 for b in six_candidates(m,f)} for j,f in zip(s,children(s))]
                    for bits in product(*forecasts):
                        assert any(all(j==a or (a-j)%m%2==bit for j,bit in zip(s,bits)) for a in s)
                    count+=1
    assert count==8849
    print(f"{count} decorated seven-point/five-block chambers survive every lower forecast combination")


if __name__=="__main__":
    audit_six()
    audit_seven()
    for m,d in ((83,(0,2,31,34,37,54,57,64)),(89,(0,2,33,36,39,58,61,68)),
                (149,(0,4,57,64,67,98,103,116)),(101,(0,2,23,26,37,66,95,98))):
        lower=[revised(m,f) for f in children(d)]
        leaders=candidates(m,d,lower)
        assert leaders==(d[:2] if m!=101 else ())
        print(f"m={m}: eight-point leaders {leaders}")
