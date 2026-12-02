"""Count the five-gap obstruction to keeping the complete H3 memberships."""
from fractions import Fraction
from itertools import product
from math import comb

from check_complete_three_blocks import member


def primitive_count(m):
    gaps=range(3,(m+2)//3,2)  # 3*g < m
    coeff={0:1}
    for _ in range(5):
        new={}
        for a,n in coeff.items():
            for g in gaps:
                if a+g<=m:
                    new[a+g]=new.get(a+g,0)+n*(g-1)
        coeff=new
    rooted=coeff.get(m,0)
    repeated=m//5-1 if m%5==0 and m//5 in gaps else 0
    n,remainder=divmod(rooted-repeated,5)
    assert remainder==0
    return n


def exact_tapes(m):
    starts,ends=set(),set()
    necklaces=0
    def layouts(prefix,left):
        if len(prefix)==5:
            if left==0:
                yield tuple(prefix)
            return
        for g in range(3,min(left+1,(m+2)//3),2):
            yield from layouts(prefix+[g],left-g)
    for gs in layouts([],m):
        for lengths in product(*(range(1,g) for g in gs)):
            rooted=tuple(zip(gs,lengths))
            if any(rooted==rooted[i:]+rooted[:i] for i in range(1,5)):
                continue
            if any(rooted[i:]+rooted[:i]<rooted for i in range(1,5)):
                continue
            s=[]
            tape=['0']*m
            x=0
            for g,run in rooted:
                s.append(x)
                x=(x+g)%m
                for u in range(run):
                    tape[(x-u)%m]='1'
            X=''.join(tape)
            for j in s:
                w=X[j+1:]+X[:j]
                assert X[j]=='1' and w.count('10')==4 and not member(w)
                assert w not in starts
                starts.add(w)
                k=(j+1)%m
                w=X[k+1:]+X[:k]
                assert X[k]=='0' and w.count('10')==4 and member(w)
                assert w not in ends
                ends.add(w)
            sharp=[tuple((j-r-1)%m%2 for j in s) for r in range(m)]
            assert min(sum(z) for z in sharp)==2
            necklaces+=1
    assert necklaces==primitive_count(m) and len(starts)==len(ends)==5*necklaces and not starts & ends
    print('actual primitive tapes, distinct protected four-descent words',m,necklaces,len(starts)+len(ends),flush=True)


def check_tradeoff(m, gs):
    sites=[0]
    for g in gs[:-1]:
        sites.append(sites[-1]+g)
    near=sum(1<<j for j in sites)
    far=sum(1<<((j+1)%m) for j in sites)
    def visit(j,w,pop):
        if j>=m:
            if w&1 and w&(1<<(m-1)):
                return
            delta=(m-1)//2-pop
            errors=bin(w&near).count('1')+5-bin(w&far).count('1')
            assert errors+2*delta>=4
            return
        visit(j+1,w,pop)
        visit(j+2,w|(1<<j),pop+1)
    visit(0,0,0)


def fractions():
    a=Fraction(1,3)
    r=1-a
    single=r**9+9*a*r**8
    r=1-2*a
    double=r**9+18*a*r**8+72*a*a*r**7
    within=1-5*single+10*double
    assert (single,double,within)==(Fraction(2816,19683),Fraction(91,19683),Fraction(2171,6561))
    loss=within/Fraction(20)
    assert loss==Fraction(2171,131220)
    return loss


if __name__=='__main__':
    for m in (15,21,27,33,45,51,75,99):
        n=primitive_count(m)
        print('m, primitive obstructed necklaces, required changes, whole four-descent layer',
              m,n,4*n,comb(m,9),flush=True)
    print('asymptotic change fraction',fractions(),flush=True)
    for m in (15,21):
        exact_tapes(m)
    check_tradeoff(15,(3,3,3,3,3))
    check_tradeoff(21,(3,3,5,5,5))
    check_tradeoff(21,(3,5,3,5,5))
    assert 4*primitive_count(33)-4*791==380068
