"""Encode the five-/six-point closure identities and monotone quantile cutoffs.

This search only produces a candidate. check_prime_selector_five_table.py
checks a table using the actual geometric choices, independently of these
clauses and of the Boolean solver.
"""
from itertools import combinations, product
from collections import defaultdict
from pathlib import Path
import subprocess, sys, json
import argparse
parser=argparse.ArgumentParser(description="Synthesize the universal five-block cutoff table")
parser.add_argument("cnf", type=Path)
parser.add_argument("--z3",type=Path)
parser.add_argument("--table",type=Path)
args=parser.parse_args()
M=75
vmap={};groups=defaultdict(list); clauses={(1,)}; patterns=set()
def clause(lits):
    if 1 in lits:return
    lits=set(lits)-{-1}
    if any(-x in lits for x in lits):return
    clauses.add(tuple(sorted(lits)))
def regions():
    for inside in combinations(range(1,M),4):
        if len({0,*[x%5 for x in inside]})!=5: continue
        D=(0,)+inside
        gaps=tuple(b-a for a,b in zip(D,(*D[1:],M)))
        if any(gaps[i:]+gaps[:i]<gaps for i in range(1,5)):continue
        yield D
def row(D,M=75):
    unit=M//15
    T=[]
    for i in range(5):
        # After removing i start at i-1. The first block has two marks;
        # the two other blocks are singletons.
        aligned=[D[k%5]+M*(k//5) for k in range(i-1,i+4)]
        p0,j,q,B,C=aligned
        rights=[q,B,C]
        w=max(range(3),key=lambda l:3*rights[l]-l*M)
        if w:
            # upper mark i+2 or i+3; clockwise gap counts, independent of coordinates
            parity=(w+1)%2
            # t = chi(old_choice-j) XOR parity of j in the abstraction with D[0] even
            T.append(1 if parity^(i%2) else -1)
            continue
        r=q;b=B;c=C;p=p0
        if 3*c-2*M>3*b-M and 3*p<=3*c-2*M:
            T.append(1 if 1^(i%2) else -1)
            continue
        B=b-r;C=c-r;Y=p-r+M
        key=(B//unit,C//unit,int(B%unit<C%unit),Y//unit,int(B%unit<Y%unit)+int(C%unit<Y%unit))
        if key not in vmap:
            vmap[key]=len(vmap)+2
            groups[key[:3]].append((key[3:],vmap[key]))
        # positive variable -> pick p = i-1 => wraps four odd gaps, distance even.
        T.append(vmap[key] if i%2 else -vmap[key])
    return tuple(T)
for D in regions():
    T=row(D);patterns.add(T)
for T in patterns:
    for i,j,k in combinations(range(5),3):
        a=[T[i],-T[j],T[k]]
        clause(a);clause([-x for x in a])
print('collecting six-point substitutions',flush=True)
for bins in product(range(15),repeat=5):
    D=(0, *sorted(6*b+i+1 for i,b in enumerate(bins)))
    A=row((D[0],*D[2:]),90)
    B=row(D[1:],90)
    assert A[0]==B[0]
    for z in (B[1],B[4]):
        clause([A[0],-A[1],-A[4],z])
for v in groups.values():
    v.sort()
    for old,new in zip(v,v[1:]):
        clause([-old[1],new[1]])
cnf=args.cnf
cnf.write_text(f'p cnf {len(vmap)+1} {len(clauses)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in clauses))
print('patterns',len(patterns),'vars',len(vmap),'groups',len(groups),'clauses',len(clauses),flush=True)
if not args.z3: sys.exit(0)
r=subprocess.run([args.z3,'-dimacs',str(cnf)],stdout=subprocess.PIPE,check=True)
out=r.stdout.decode().splitlines()
print(out[0],flush=True)
if args.table and any(x=='s SATISFIABLE' for x in out):
    trues={int(s) for l in out for s in (l[2:].split() if l.startswith('v ') else []) if int(s)>0}
    table={str(k):[list(k),min([x for x,vn in vs if vn in trues]+[(16,0)])] for k,vs in groups.items()}
    args.table.write_text(json.dumps(sorted(table.values())))
