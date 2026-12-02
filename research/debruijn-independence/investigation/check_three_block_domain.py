"""Check the maximal hereditary descent-selector domain at circumference 3p."""
from sys import argv
from itertools import combinations
from check_prime_selector_three_runs import gaps


def choose(points,m):
    p = m//3
    odd = [i for i,g in enumerate(gaps(m,points)) if g%2]
    start = (odd[0]+1)%len(points)
    line = list(points[start:])+[x+m for x in points[:start]]
    if len(odd)==1:
        return next(x%m for x in line if x>line[-1]-2*p)
    assert len(odd)==3
    scores = []
    block = 0
    for i,x in enumerate(line):
        if i:
            block += (x-line[i-1])%2
        scores.append(x-p*block)
    top = [x%m for x,s in zip(line,scores) if s==max(scores)]
    if len(top)==1:
        return top[0]
    assert len(top)==2
    a,b = top
    return a if (b-a)%m==p else b


def verify(m):
    cache = {}
    ties = checked = 0
    p = m//3
    for k in range(1,m//2+1):
        for pts in combinations(range(m),k):
            gs = gaps(m,pts)
            if min(gs)<2 or sum(g%2 for g in gs)>3:
                continue
            s = set(pts)
            if any((x+p)%m in s and (x+2*p)%m in s for x in s):
                continue
            a = choose(pts,m)
            cache[pts] = a
            if k>1:
                for x in pts:
                    if x!=a:
                        b = cache[tuple(y for y in pts if y!=x)]
                        assert (a-x)%m%2==(b-x)%m%2
                        checked += 1
            if any((x+p)%m in s for x in s):
                ties += 1
    for pts,a in cache.items():
        moved = tuple(sorted((x+1)%m for x in pts))
        assert cache[moved]==(a+1)%m
    print(f'm={m} rooted masks={len(cache)} containing aligned pairs={ties} nonwinner deletions={checked}',flush=True)


if __name__=='__main__':
    for m in map(int,argv[1:] or ('9','15','21')):
        verify(m)
