"""Verify a packed fixed-axis coloring, or emit the sharpness SAT instance."""

import argparse
import gzip
from pathlib import Path

from low_amplitude import coefficient_grid, signed_sums


ROOT = Path(__file__).resolve().parent.parent


def signs(n):
    h = n//2
    mask = (1<<h)-1
    M = (2*n+8)**2+1
    grid = coefficient_grid(n,1000*(n+1)**5*M**n)
    left = signed_sums(grid[:h])
    right = signed_sums(grid[h:])
    def xy(w):
        a,b = left[w&mask]
        c,d = right[w>>h]
        return a+c,b+d
    for w in range(1<<n):
        inv = (2*w & ((1<<n)-1)) | (1^(w>>(n-1)))
        a,b = xy(w)
        c,d = xy(inv)
        # W=(1-zeta)Z; tau^{-1} multiplies Z by zeta. The signs of the
        # two coordinates, including exact zeros, follow by the algebraic
        # gap and the absolute coefficient errors used in the disk checker.
        x,y = a-c,b-d
        sign = int(x>4*n)-int(x < -4*n)
        if sign==0:
            sign = int(y>4*n)-int(y < -4*n)
        yield sign


def necklaces(n):
    N=1<<n
    mask=N-1
    seen=bytearray(2*N)
    for start in range(2*N):
        if seen[start]:
            continue
        labels=[]
        v=start
        while not seen[v]:
            seen[v]=1
            labels.append(v & mask)
            v=(2*v & (2*N-1)) | (v>>n)
        yield labels


def forward_rail(n):
    # First physical letter is the least significant bit.
    return [((1<<t)-1)<<(n-t) for t in range(n+1)]


def verify(n,packed,check_rail=True):
    N=1<<n
    C=N//2
    assert len(packed)==(C+7)//8
    color=bytearray((packed[q//8]>>(q%8))&1 for q in range(C))
    selected=bytearray(N)
    for w,s in enumerate(signs(n)):
        a,b=color[w%C],color[w>>1]
        if s>0: assert a or b
        if s<0: assert not (a and b)
        if s==0: assert a!=b
        selected[w]=a==0 and b==1
    count = 0
    for ns in necklaces(n):
        assert sum(selected[w] for w in ns)==(len(ns)-1)//2
        count+=1
    size=sum(selected)
    assert 4*size==2*N-count
    simple=None
    if check_rail:
        rail=forward_rail(n)
        for t,w in enumerate(rail):
            assert selected[w]==t%2
            selected[w]^=1
        simple=sum(selected)
        assert simple==size+1
        for w in range(N):
            if selected[w]:
                y=w>>1
                assert y==w or not selected[y]
                assert y+C==w or not selected[y+C]
    print(f'n={n} looped={size} simple={simple} ordinary_necklaces={count}',flush=True)


def write_cnf(n,path,rail=True):
    C=1<<(n-1)
    N=2*C
    variables=C+N
    clauses=0
    with path.open('w') as f:
        f.write(' '*79+'\n')
        def add(*xs):
            nonlocal clauses
            f.write(' '.join(map(str,xs))+' 0\n')
            clauses+=1
        for w,s in enumerate(signs(n)):
            a,b,e=1+w%C,1+(w>>1),C+w+1
            if s>0:
                add(a,b);add(-a,-b,e)
            elif s<0:
                add(-a,-b);add(a,b,e)
            else:
                add(a,b);add(-a,-b)
        if rail:
            rr=forward_rail(n)
            odd=set(rr[1::2]);even=set(rr[::2])
            for w in odd:
                add(-(1+w%C));add(1+(w>>1))
            def exclude(w):add(1+w%C,-(1+(w>>1)))
            for w in even:
                exclude(w)
                neighbors=(w>>1,(w>>1)|C,2*w & (N-1),(2*w & (N-1))|1)
                for y in neighbors:
                    if y!=w and y not in odd:
                        assert y not in even
                        exclude(y)
        for ns in necklaces(n):
            if len(ns)<2:
                continue
            last=0
            # Sequential at-most-one on monochromatic arc indicators.
            for w in ns[:-1]:
                e=C+w+1
                variables+=1
                add(-e,variables)
                if last:
                    add(-last,variables);add(-e,-last)
                last=variables
            add(-(C+ns[-1]+1),-last)
        f.seek(0)
        f.write(f'p cnf {variables} {clauses}'.ljust(79))


def unpack_solver(n,path):
    C=1<<(n-1);packed=bytearray((C+7)//8)
    with path.open() as f:
        for line in f:
            if line.startswith('v '):
                for s in line[2:].split():
                    i=int(s)-1
                    if 0<=i<C: packed[i//8] |= 1<<(i%8)
    return bytes(packed)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('order',type=int)
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument('--cnf',type=Path)
    modes.add_argument('--from-solution',type=Path)
    parser.add_argument('--no-rail',action='store_true')
    parser.add_argument('--bitmap',type=Path)
    args=parser.parse_args();n=args.order
    if n<2 or n%2:parser.error('choose a positive even order')
    target=args.bitmap or ROOT/'certificates'/f'fixed-axis-{n}.colors.gz'
    if args.cnf:
        write_cnf(n,args.cnf,not args.no_rail)
    elif args.from_solution:
        data=unpack_solver(n,args.from_solution)
        verify(n,data,not args.no_rail)
        target.write_bytes(gzip.compress(data,mtime=0))
    else:
        verify(n,gzip.decompress(target.read_bytes()),not args.no_rail)
