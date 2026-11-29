"""Encode an exact fixed-graph gluing in the order of OMA.R45's Lean checker."""
from itertools import combinations, product
from pathlib import Path
import argparse
import json

def edge(mask, i, j):
    i, j = sorted((i, j))
    return (mask >> (j * (j - 1) // 2 + i)) & 1

def autos(n, mask):
    deg = [sum(edge(mask, i, j) for j in range(n) if i != j) for i in range(n)]
    done = []
    def visit(p):
        i = len(p)
        if i == n:
            done.append(tuple(p))
            return
        for v in range(n):
            if v in p or deg[i] != deg[v]:
                continue
            if all(edge(mask, i, j) == edge(mask, v, z) for j, z in enumerate(p)):
                visit(p + [v])
    visit([])
    return done

def cliques(n, mask, size, color):
    return [ss for ss in combinations(range(n), size)
            if all(edge(mask, i, j) == color for i, j in combinations(ss, 2))]

def encode(n, left, right, d, num_specs):
    L, R = autos(n, left), autos(16, right)
    ramsey = []
    for b, k in [(True, 4), (False, 5)]:
        for size in range(1, k):
            for s, t in product(cliques(n, left, size, b), cliques(16, right, k-size, b)):
                ramsey.append([(i*16+j+1)*(-1 if b else 1) for i in s for j in t])
    sym = []
    specs = []
    nv = 16*n
    sym_candidates = list(product(range(len(L)),range(len(R))))[1:]
    if len(sym_candidates)>num_specs:
        sym_candidates = [sym_candidates[(len(sym_candidates)-1)*i//(num_specs-1)] for i in range(num_specs)]
    for ai,gi in sym_candidates:
        diff = [(i*16+j+1,L[ai][i]*16+R[gi][j]+1) for j in range(16) for i in range(n)
                if i != L[ai][i] or j != R[gi][j]][:d]
        specs.append((ai,gi,d))
        previous = []
        for i,(u,v) in enumerate(diff):
            sym.append([u,-v]+previous)
            if i+1<len(diff):
                nv += 1
                sym.extend([[nv,-u,-v]+previous,[u,v,nv]+previous])
                previous=[-nv]
    return ramsey, sym, nv, dict(n=n, left=left, right=right, autsL=L, autsG=R,
                    specs=specs, nRamsey=len(ramsey),nSym=len(sym))

if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('prefix')
    ap.add_argument('--size',type=int,default=8)
    ap.add_argument('--left',type=int,default=59186376)
    ap.add_argument('--right',type=lambda s:int(s,0),default=0xcb94e332f53ae143a3b6933356490b)
    ap.add_argument('--depth',type=int,default=6)
    ap.add_argument('--specs',type=int,default=64)
    a=ap.parse_args()
    ram,sym,nv,meta=encode(a.size,a.left,a.right,a.depth,a.specs)
    with Path(a.prefix+'.cnf').open('w') as out:
        print('p cnf',nv,len(ram)+len(sym),file=out)
        for clause in ram+sym: print(*clause,0,file=out)
    Path(a.prefix+'.json').write_text(json.dumps(meta))
    print('automorphisms and constraints',len(meta['autsL']),len(meta['autsG']),len(ram),len(sym))
