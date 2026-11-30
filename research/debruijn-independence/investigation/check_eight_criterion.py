"""Compare the ordered insertion criterion with direct eight-mark deletion tests."""
from itertools import accumulate,combinations
import argparse
from seven_selector import choose


def insertion_type(m, root, anchor):
    """The root precedes all six anchor marks in their cyclic rooted order."""
    z=root
    a,b,*outer=anchor
    pure=tuple(sorted((z,*anchor)))
    winner=choose(m,pure)
    k=(z,*anchor).index(winner)
    candidate=tuple(sorted((z,b,*outer)))
    movement=choose(m,candidate)==z
    if k==2:
        deleted=tuple(x for x in pure if x!=b)
        h=(choose(m,deleted)-b)%m%2
    else:
        h=None
    return k,movement,h


def result(left,right):
    previous,move_p,_=left
    k,move_q,h=right
    if k not in (2,4,6): return True
    e_q=previous==0
    e_a=move_p and not move_q
    if k!=2 or h==0: return not(e_q or e_a)
    return not(e_q and not e_a)


def test(m,x):
    left,right=(insertion_type(m,z,x[2:]) for z in x[:2])
    lower=[choose(m,tuple(v for v in x if v!=j)) for j in x]
    actual=any(all(a==j or (a-j)%m%2==(b-j)%m%2 for j,b in zip(x,lower)) for a in x)
    assert result(left,right)==actual,(m,x,left,right,lower)
    return actual


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("circumferences",type=int,nargs="*")
    args=parser.parse_args()
    assert not test(101,(0,2,23,26,37,66,95,98))
    assert test(157,(0,8,33,40,55,98,151,154))
    for m in args.circumferences:
        excess=(m-23)//2
        count=0
        for bars in combinations(range(excess+7),7):
            gaps=tuple((2 if i==0 else 3)+2*(b-a-1)
                       for i,(a,b) in enumerate(zip((-1,)+bars,bars+(excess+7,))))
            points=(0,*list(accumulate(gaps))[:-1])
            test(m,points)
            count+=1
        print(f"m={m}: all {count} direct and reduced tests agree")
