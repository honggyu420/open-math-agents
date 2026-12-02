"""Compare the predicted context factors and all physical pairs of a one-odd-gap circle."""
from collections import defaultdict
from sys import argv


def descents(word):
    return [i for i in range(len(word)-1) if word[i:i+2]=='10']


def is_one_change(sites):
    return sum((x-y)%2 for x,y in zip(sites,sites[1:])) == 1


def verify(n):
    m = n+1
    h = n//2
    model = set()
    covered = set()
    factors = 0
    for x in range(1 << (n-1)):
        v = format(x, f'0{n-1}b')
        sites = descents(v)
        if not is_one_change(sites) or sites[0]%2:
            continue
        rows = {i+v for i in '01' if i <= v[0]}
        columns = {v+j for j in '01' if j >= v[-1]}
        assert not (rows|columns) & covered
        covered.update(rows|columns)
        model.update((a,b) for a in rows for b in columns)
        factors += 1
    assert covered == {w for x in range(1 << n) for w in [format(x,f'0{n}b')] if is_one_change(descents(w))}
    prefix = lambda a: 1 if a==0 else 4*3**(a-1)
    assert factors == sum(2*(h-a-b-2)*prefix(a)*prefix(b) for a in range(h-2) for b in range(h-2-a))
    actual = set()
    seen = set()
    for x in range(1 << m):
        v = format(x,f'0{m}b')
        if v in seen:
            continue
        seen.update(v[i:]+v[:i] for i in range(m))
        sites = descents(v+v[:1])
        if len(sites)<2:
            continue
        after = [d for prev,d in zip(sites[-1:]+sites,sites) if (d-prev)%m%2]
        if len(after)!=1:
            continue
        d = after[0]
        windows = [(v+v)[i+1:i+1+n] for i in range(m)]
        for t in range(0,m-1,2):
            a,b = (windows[(d+t+j)%m] for j in (0,1))
            assert (a in covered)==(b in covered)
            if a in covered:
                actual.add((a,b))
    assert actual == model
    print(f'n={n} one-change words={len(covered)} factors={factors} paired omissions={len(actual)}',flush=True)


if __name__ == '__main__':
    for n in map(int,argv[1:] or range(6,17,2)):
        verify(n)
