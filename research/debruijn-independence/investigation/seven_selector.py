"""Evaluate and audit the explicit affine seven-point and short-arc selector."""
import argparse
from collections import Counter
import gzip
from pathlib import Path
from functools import lru_cache
from math import gcd, prod
from check_prime_selector_five_runs import blocks
from check_prime_selector_five_table import classify, choose_mask
from descent_search import necklaces


@lru_cache(maxsize=1)
def repair_table():
    return gzip.decompress(Path(__file__).with_name("universal-seven-switches.bin.gz").read_bytes())


def five_block_leader(m, runs, universal):
    reps = tuple(run[-1] for run in runs)
    winning = classify(m, reps)
    right = reps[winning]
    for earlier in runs[winning][:-1]:
        offsets = tuple(sorted((x-right)%m for x in reps+(earlier,)))
        replacement = offsets[1:]
        alternative = replacement[classify(m,replacement)]
        if alternative%2 == 0:
            continue
        k = max(range(6),key=lambda i:7*offsets[i]-i*m)
        move = k%2
        if universal:
            coordinates = sorted(divmod(15*((x-earlier)%m),m) for x in reps)
            key=0
            for integer,fraction in sorted(coordinates,key=lambda pair:pair[1]):
                key=15*key+integer
            move=(repair_table()[key//4]>>(2*(key%4)+move))&1
        if move:
            return earlier%m
    return right%m


@lru_cache(maxsize=200000)
def choose(m, marks, universal=True):
    """Take a nonempty sorted tuple of nonadjacent marks and return a site or None."""
    if not marks or m%2==0 or gcd(m,105)!=1:
        raise ValueError("need nonempty marks on an odd circumference coprime to 105")
    runs = blocks(m,marks)
    if len(runs)<=3:
        return choose_mask(m,marks)
    if len(runs)==5:
        return five_block_leader(m,runs,universal)
    if len(marks)==len(runs)==7:
        lower = [(j,choose(m,tuple(x for x in marks if x!=j),universal)) for j in marks]
        winners = [a for a in marks if all(a==j or (a-j)%m%2==(b-j)%m%2 for j,b in lower)]
        assert len(winners)<=1
        return next(iter(winners),None)
    if universal: return None
    for i,v in enumerate(marks):
        if 7*((marks[i-1]-v)%m)<m:
            return v
    return None


def audit_circles(m,universal):
    admitted=pure=all_pure=0
    for mask,_ in necklaces(m):
        if not mask: continue
        marks=tuple(i for i in range(m) if mask>>i&1)
        a=choose(m,marks,universal)
        if len(marks)==7 and len(blocks(m,marks))==7:
            all_pure+=1
            pure+=a is not None
        if a is None: continue
        admitted+=1
        for j in marks:
            if j!=a:
                b=choose(m,tuple(x for x in marks if x!=j),universal)
                assert b is not None and (a-j)%m%2==(b-j)%m%2
        shifted=tuple(sorted((x+1)%m for x in marks))
        assert choose(m,shifted,universal)==(a+1)%m
    print(f"m={m}: all deletions on {admitted} admitted necklaces, including {pure}/{all_pure} pure seven")


def audit_arc(m):
    count=0
    def visit(marks):
        nonlocal count
        assert choose(m,marks,False)==0
        count+=1
        for x in range(marks[-1]+2,(m-1)//7+1):
            visit(marks+(x,))
    visit((0,))
    print(f"m={m}: all {count} short-arc masks rooted at their first mark")


def audit_eight_boundaries():
    examples = [
        (101, (0,2,23,26,37,66,95,98), (66,0,0,23,66,23,66,26), ()),
        (157, (0,8,33,40,55,98,151,154), (40,0,0,55,0,151,98,40), (0,8)),
    ]
    for m,marks,expected_lower,expected_winners in examples:
        lower = tuple(choose(m,tuple(x for x in marks if x!=j)) for j in marks)
        winners = tuple(a for a in marks if
                        all(a==j or (a-j)%m%2==(b-j)%m%2 for j,b in zip(marks,lower)))
        assert lower==expected_lower and winners==expected_winners
        print(f"m={m}, eight-mark shape {marks}, deletion leaders {lower}, feasible leaders {winners}")
    m,marks,lower,_=examples[0]
    values={j:1-(b-j)%m%2 for j,b in zip(marks,lower)}
    values.update({j+1:1-values[j] for j in marks})
    assert all((values[a]^values[b])!=(b-a)%2 for a,b in ((1,2),(24,26),(67,95)))
    assert prod((y-x)%m-1 for x,y in zip(marks,marks[1:]+marks[:1]))==1254400
    mismatch=Counter(sum(((j-r-1)%m%2)!=b for j,b in values.items()) for r in range(m))
    assert mismatch=={4:14,5:1,6:17,7:2,8:32,9:4,10:16,11:1,12:14}
    assert min(len(set(marks)^{(x+k)%m for x in marks}) for k in range(1,m))==8
    print("m=101: 1,254,400 disjoint groups of protected words, at least four changed in each")
    m=53
    reps=(4,15,36,39,42)
    assert choose(m,(0,*reps))==0 and choose(m,(2,*reps))==4
    print("m=53, earlier candidate zero accepted and candidate two declined on the same five right ends")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--circles",type=int,nargs="*",default=[])
    parser.add_argument("--arc",type=int,nargs="*",default=[])
    parser.add_argument("--affine",action="store_true",help="check the simpler affine rule")
    parser.add_argument("--pure",type=int,nargs="*",default=[],help="enumerate pure seven necklaces")
    parser.add_argument("--boundary",action="store_true",help="verify eight-mark extension obstructions")
    args=parser.parse_args()
    if args.boundary: audit_eight_boundaries()
    for m in args.circles: audit_circles(m,not args.affine)
    for m in args.arc: audit_arc(m)
    if args.pure:
        from check_seven_certificate import pure_circles
        for m in args.pure:
            total=0
            for marks in pure_circles(m):
                assert choose(m,marks) in marks, marks
                total+=1
            print(f"m={m}: universal rule accepted all {total} pure seven necklaces",flush=True)
