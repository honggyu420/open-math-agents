"""Verify constructive exact-winner domains and the binary-chain obstruction."""
from fractions import Fraction
from itertools import combinations, permutations


def first_in_semicircle(m,h,points):
    seq=sorted((h*x % m,x) for x in points)
    if len(seq)==1:
        return seq[0][1]
    gaps=[((seq[i][0]-seq[i-1][0])%m,i) for i in range(len(seq))]
    gap,i=max(gaps)
    return seq[i][1] if 2*gap>m else None


def source_order(m,points):
    """Find a linear order with consistent orientations on equal cyclic differences."""
    def orient(a,b):
        d=(b-a)%m
        return min(d,m-d),d<m-d
    def extend(left,decisions):
        if not left:
            return ()
        for a in left:
            signs=decisions.copy()
            other=tuple(b for b in left if b!=a)
            for b in other:
                key,sgn=orient(a,b)
                if key in signs and signs[key]!=sgn:
                    break
                signs[key]=sgn
            else:
                remaining=extend(other,signs)
                if remaining is not None:
                    return (a,)+remaining
        return None
    return extend(tuple(points),{})


def ceiling_mask(m):
    L=(m-1).bit_length()
    terms=[(m+(1<<i)-1)//(1<<i) for i in range(L,-1,-1)]
    assert terms[0]==1 and terms[1]==2 and terms[-1]==m
    assert all(2*a-b in (0,1) for a,b in zip(terms,terms[1:]))
    for c in range(1,m):
        s={0}|{t*c%m for t in terms[:-1]}
        if all((x+1)%m not in s for x in s):
            return c,s
    return None


def small_exceptions():
    for m in (3,5,7,11,13):
        tested=0
        for k in range((m-1).bit_length()+1,m//2+1):
            for tail in combinations(range(2,m-1),k-1):
                s=(0,)+tail
                if any(y-x==1 for x,y in zip(s,s[1:])):
                    continue
                if s!=min(tuple(sorted((y-x)%m for y in s)) for x in s):
                    continue
                assert source_order(m,s) is not None
                tested+=1
        assert tested=={3:0,5:0,7:0,11:1,13:8}[m]
        print('m',m,'admissible necklaces at or above lower bound',tested)
    s=(0,2,4,6,9,12)
    assert source_order(17,s) is None
    assert all((x+1)%17 not in s for x in s)
    for m in (19,23,29,31,37,41,43):
        c,s=ceiling_mask(m)
        assert c==3 and source_order(m,s) is None


def additive_rows(m,tops):
    coords={}
    n=0
    for i,s in enumerate(tops):
        for x in s[1:]:
            coords[i,x]=n
            n+=1
    pairs={}
    rows=[]
    for i,s in enumerate(tops):
        for a,b in permutations(s,2):
            d=(b-a)%m
            row=[0]*n
            if (i,b) in coords:
                row[coords[i,b]]+=1
            if (i,a) in coords:
                row[coords[i,a]]-=1
            if d in pairs:
                delta=[x-y for x,y in zip(row,pairs[d])]
                if any(delta):
                    rows.append(delta)
            else:
                pairs[d]=row
    return rows,n


def rank(rows,p=None):
    if not rows:
        return 0
    a=[[x%p if p else Fraction(x) for x in row] for row in rows]
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[r],a[i]=a[i],a[r]
        inv=pow(a[r][j],-1,p) if p else 1/a[r][j]
        for i in range(r+1,len(a)):
            fac=a[i][j]*inv
            if fac:
                a[i]=[(x-fac*y)%p if p else x-fac*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def sharp_prime_cores():
    for m in (31,127,257,8191,65537):
        points=[0]
        x=1
        while x not in points:
            points.append(x)
            if x==m-1:
                break
            x=2*x%m
        s=tuple(sorted(3*x%m for x in points))
        assert all((x+1)%m not in s for x in s)
        assert len(s)==(m-1).bit_length()+1
        assert source_order(m,s) is None
        rows,n=additive_rows(m,[s])
        assert rank(rows)==n and rank(rows,m)==n-1
        print('m',m,'exact minimum admissible top size',len(s),'additive ranks',n,n-1)


def check():
    for m in (11,13,17,19):
        eligible=0
        for mask in range(1,1<<m):
            if mask&1==0 or mask&((mask<<1)|(mask>>(m-1))):
                continue
            s=tuple(i for i in range(m) if mask>>i&1)
            for h in range(1,m):
                w=first_in_semicircle(m,h,s)
                if w is None:
                    continue
                eligible+=1
                for j in s:
                    if j!=w:
                        assert first_in_semicircle(m,h,tuple(x for x in s if x!=j))==w
                for t in (1,3):
                    assert first_in_semicircle(m,h,tuple((x+t)%m for x in s))==(w+t)%m
        print('m',m,'tested mask/multiplier pairs',eligible)
    small_exceptions()
    for m in (101,211,509,1009,4001,10007,65537):
        ans=ceiling_mask(m)
        assert ans is not None
        c,s=ans
        if len(s)<=16:
            assert source_order(m,s) is None
        print('m',m,'ceiling-halving marks',len(s),'multiplier',c)
    sharp_prime_cores()
    m=101
    masks=[(0,1,16),(7,40,75)]
    # Differences within masks may be one in this abstract dilation check.
    good=[h for h in range(1,m) if all(first_in_semicircle(m,h,s) is not None for s in masks)]
    assert good and len(good)+1 >= m*9/4**4
    print('m 101 joint multipliers',len(good))


if __name__=='__main__':
    check()
