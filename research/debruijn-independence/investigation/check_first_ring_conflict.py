"""Verify a reported first-ring contradiction by local odd-cycle enumeration."""
import argparse
from pathlib import Path
from check_repeated_fibers import build, rotation_minimum


def check(m, proof, variants=None):
    pins, repeated, *_ = build(m,variants=variants)
    mask = (1 << m) - 1
    def completions(x):
        return {rotation_minimum(2*x+b,m)[0] for b in (0,1)}
    def center(x):
        orbit, *_ = completions(x) & repeated
        desc = orbit & ~(((orbit<<1)&mask) | (orbit>>(m-1)))
        return rotation_minimum(desc,m)[0]
    def label(circle):
        bits=f'{circle:0{m}b}'
        for p in range(1,m+1):
            if m%p==0 and bits==bits[:p]*(m//p):return bits[:p]
    def sites(orbit):
        seq=[]
        for _ in range(m):
            seq.append(orbit>>1)
            orbit=((orbit<<1)&mask) | (orbit>>(m-1))
        return seq
    kind, *lines = proof.read_text().splitlines()
    paths=[[divmod(int(item),2) for item in row.split()] for row in lines]
    assert len(paths)==2 and all(paths)
    centers=set(); claims=set(); pin_words=set()
    if kind=='pins':
        for row in paths:
            x,b = row[0];assert pins.get(x)==b
            centers.add(center(x));pin_words.add(x)
        (x,b),(y,c)=paths[0][-1],paths[1][-1]
        assert x==y and b!=c
    else:
        assert kind=='cycle' and paths[0][0]==paths[1][-1] and paths[1][0]==paths[0][-1]
        (x,b),(y,c)=paths[0][0],paths[0][-1];assert x==y and b!=c
    for row in paths:
        for (x,b),(y,c) in zip(row,row[1:]):
            if pins.get(y)==c:
                centers.add(center(y));pin_words.add(y);continue
            adjacency = x!=y and (x>>1==y%(1<<(m-2)) or y>>1==x%(1<<(m-2)))
            if b==1 and c==0 and adjacency:continue
            for orbit in sorted((completions(x) & completions(y)) - repeated):
                seq=sites(orbit);fixed=[w for w in seq if w in pins]
                if not fixed:continue
                phases=[{w for j,w in enumerate(seq) if (j-i)%m%2} for i in range(m)]
                compatible=[phase for phase in phases if all(int(w in phase)==pins[w] for w in fixed)]
                if compatible and all((x in phase)!=bool(b) or (y in phase)==bool(c) for phase in compatible):
                    centers.update(center(w) for w in fixed);claims.add(orbit);pin_words.update(fixed);break
            else:
                raise ValueError(f'unjustified implication {(x,b)} -> {(y,c)}')
    print(f'm={m}, paths of {len(paths[0])-1} and {len(paths[1])-1} implications, '
          f'{len(claims)} primitive necklaces, {len(pin_words)} specified words, '
          f'{len(centers)} repeated mask centers {sorted(label(x) for x in centers)}')
    return sorted(label(x) for x in centers)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('m',type=int);ap.add_argument('proof',type=Path)
    args=ap.parse_args();check(args.m,args.proof)
