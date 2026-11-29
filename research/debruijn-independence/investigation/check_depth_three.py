"""A local, unbounded check that fixed weight-three memberships cannot extend."""
from itertools import combinations
from z3 import And, Bool, If, Int, Not, Or, Solver, Sum, Xor, sat, unsat
from check_projected_five import color2,color3


def possible(m,positions,labels):
    """Necessary and sufficient for prescribed samples on a primitive odd cycle."""
    terms,independent=[],[]
    for i,x in enumerate(positions):
        j=(i+1)%len(positions)
        dist=positions[j]-x+(m if j==0 else 0)
        terms.append(If(Xor(Xor(labels[i],labels[j]),dist%2==1),1,0))
        independent.append(Not(And(dist==1,labels[i],labels[j])))
    return And(Sum(terms)==1,*independent)


def marked_three(n,m,positions,remaining,omitted):
    """The weight-three boundary membership at a marked location of a weight-four word."""
    circular=sorted((t for t in remaining if t!=omitted),
                    key=lambda t:(t-omitted)%6)
    i,j,k=[positions[t]-positions[omitted]+(m if t<omitted else 0) for t in circular]
    tail=If(k==n,color2(n,i,j),color3(n,i,j,k))
    head=If(i==1,color2(n,j-1,k-1),color3(n,i-1,j-1,k-1))
    return And(tail==0,head==1)


def contradiction(n,h,residue,omit):
    m=n+1
    a=2*h-2
    pos=[0,1,3,4,4+a,5+a]
    others=[z for z in range(6) if z!=omit]
    unknown={t:Bool(f'x_{omit}_{t}') for t in others}
    # Suppose the designated weight-five n-word is selected. It too belongs
    # to the weight-five circle with the bit at its omitted location set to 0.
    five=possible(m,pos,[True if t==omit else unknown[t] for t in range(6)])
    fours=[]
    for t in others:
        live=[z for z in others if z!=t]
        testpos=[k for k in others]  # t plus four other known samples
        labs=[unknown[t] if z==t else marked_three(n,m,pos,live,z) for z in testpos]
        fours.append(possible(m,[pos[z] for z in testpos],labs))
    s=Solver()
    s.add(n>=10,h>=0,n==4*h+residue,five,*fours)
    return s


if __name__=='__main__':
    n,h=Int('n'),Int('h')
    for residue in (0,2):
        for i in (0,2,4):
            s=contradiction(n,h,residue,i)
            s.set(timeout=120000)
            res=s.check()
            print(residue,i,res,s.model() if res==sat else '',flush=True)
            assert res==unsat
