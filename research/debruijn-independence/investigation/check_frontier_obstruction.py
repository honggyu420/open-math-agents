"""Prove three incompatible omissions from a small list of repeated-fiber pins."""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

from check_repeated_fibers import build, rotation_minimum

M = 33
MASK = (1 << M)-1
WORDS = (1 << (M-1))-1
CIRCLE = 340429393
CENTERS = {'00001010001','00010010101','00010100101'}
MOVED = {'00010010101','00010100101'}


def rotate(x):
    return ((x << 1) & MASK) | (x >> (M-1))


@lru_cache(maxsize=None)
def circles(w):
    return {rotation_minimum(2*w+b,M)[0] for b in (0,1)}


@lru_cache(maxsize=None)
def windows(c):
    s = [c >> 1]
    v = rotate(c)
    while v != c:
        s.append(v >> 1)
        v = rotate(v)
    return tuple(s)


def verify(rows, allowed=CENTERS):
    assert len(rows) == 3
    variants = {name:(1,0,0) for name in MOVED}
    pins, repeated, *_ = build(M,only=allowed,variants=variants)
    used = set()
    used_pins = set()
    def pin(w):
        c, = circles(w) & repeated
        d = c & ~rotate(c)
        text = f'{rotation_minimum(d,M)[0]:033b}'
        p = next(i for i in (3,11) if text == text[:i]*(M//i))
        used.add(text[:p])
        used_pins.add(w)
    @lru_cache(maxsize=None)
    def evidence(lhs, rhs):
        x,b = divmod(lhs,2)
        y,v = divmod(rhs,2)
        if pins.get(y) == v:
            return (y,)
        if b == 1 and v == 0 and x != y and (x>>1 == y%(1 << 31) or y>>1 == x%(1 << 31)):
            return ()
        for c in circles(x) & circles(y):
            seq = windows(c)
            d = len(seq)
            if d == 1:
                continue
            ix,iy = seq.index(x),seq.index(y)
            available = [w for w in seq if w in pins]
            # The implication holds on every sharp phase with these pins.
            bad = [phase for phase in range(d)
                   if ((ix-phase)%d)%2 == b and ((iy-phase)%d)%2 != v]
            for size in range(min(2,len(available))+1):
                for group in combinations(available,size):
                    if all(any(((seq.index(w)-s)%d)%2 != pins[w] for w in group) for s in bad):
                        return group
        return None
    def simplify(row):
        n = len(row)
        best = [(n+1,None)]*n
        for j,literal in enumerate(row):
            x,b = divmod(literal,2)
            if pins.get(x) == b:
                best[j] = (1,None)
            for i in range(j):
                if best[i][0]+1 < best[j][0] and evidence(row[i],literal) is not None:
                    best[j] = (best[i][0]+1,i)
        if best[-1][0]>n:
            raise ValueError('missing proof of an implication')
        path = []
        i = n-1
        while i is not None:
            path.append(row[i])
            i = best[i][1]
        return list(reversed(path))
    short=[]
    for row,site in zip(rows,(2,13,24)):
        path = simplify(row)
        w,b = divmod(path[0],2)
        assert pins.get(w) == b
        pin(w)
        for a,b in zip(path,path[1:]):
            for w in evidence(a,b):
                pin(w)
        assert path[-1] == 2*windows(CIRCLE)[site]
        short.append(path)
    assert len(short)==3 and len(windows(CIRCLE))==33
    for phase in range(33):
        assert any(((j-phase)%33)%2 for j in (2,13,24))
    return used,used_pins,short


if __name__ == '__main__':
    import sys
    f = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('frontier-three-zeros.txt')
    rows = [list(map(int,line.split())) for line in f.read_text().splitlines()]
    used,pins,paths = verify(rows)
    print('lengths', [len(row)-1 for row in paths], 'pin words', len(pins), 'centers',sorted(used))
    for name in sorted(used):
        defaults = build(M,[name],{name:(int(name in MOVED),0,0)})[0]
        required = {w:defaults[w] for w in pins if w in defaults}
        preserving = []
        for phase in product(range(name.count('1')), (0,1), (0,1)):
            choice = build(M,[name],{name:phase})[0]
            if all(choice[w] == b for w,b in required.items()):
                preserving.append(phase)
        print(name, len(required), 'pins, preserving (mark,flip,right):', preserving)
    if len(sys.argv)>2:
        Path(sys.argv[2]).write_text(''.join(' '.join(map(str,row))+'\n' for row in paths))
