"""Construct and verify the first three matching layers at arbitrary even order."""
from collections import Counter
import itertools
import sys


def canonical(word):
    return min(word[j:] + word[:j] for j in range(len(word)))


def gap_word(distances):
    return "".join("1" + "0" * (d-1) for d in distances)


def demand(a, b, c):
    if a == 1:
        return 0
    return b % 2 ^ (b % 2 == 1 and b >= 3 and a <= c) ^ (
        c % 2 == 1 and c >= 3 and b <= a-2)


def construct(n):
    assert n >= 6 and n % 2 == 0
    m = n+1
    labels = {"01" + "0" * (n-2)}
    def insert(ds, q):
        w = gap_word(ds)
        assert 0 < q < ds[0] and w[q] == "0"
        x = w[q+1:] + w[:q]
        assert len(x) == n and x not in labels
        labels.add(x)
    for a in range(4, n-1, 2):
        d, t = a//2, m-a
        insert((a, t), d+int(d % 2 and d>t))
    triples = {canonical((a,b,m-a-b)) for a in range(1,m-1)
               for b in range(1,m-a)}
    for ds in sorted(triples):
        def repaired_gap(a,b,c):
            value = demand(a,b,c)
            # The clockwise neighboring gap is cleared in the old target.
            if a == c and a % 2 and 3 <= b < a:
                value ^= 1
            # The newly extended gap is cleared in the new target.
            if a == b+2 and a % 2 == 0 and 3 <= c < a-1 and (a-1) % 2 and c % 2:
                value ^= 1
            return value
        spots = [j for j in range(3) if repaired_gap(*((ds+ds)[j:j+3]))]
        assert len(spots) <= 1
        if not spots:
            continue
        i = spots[0]
        a,b,c = (ds+ds)[i:i+3]
        q = 3 if b == c == 1 else 1
        insert((a,b,c),q)
    return labels


def check(n):
    m = n+1
    labels = construct(n)
    incidence = Counter(canonical(x + bit) for x in labels for bit in "01")
    assert max(incidence.values()) == 1
    omit = {"0"*m, canonical("11"+"0"*(m-2))}
    for k in range(4):
        for inds in itertools.combinations(range(m), k):
            w = "".join("1" if j in inds else "0" for j in range(m))
            assert incidence[canonical(w)] == (canonical(w) not in omit)
    root = "0" * (n-1)
    def g(x):
        return 1 ^ (x in labels) ^ (x[:-1] == root)
    def potential(v):
        u, t = root, 0
        for bit in v:
            x = u + bit
            t ^= g(x)
            u = x[1:]
        return t
    for k in range(4):
        for inds in itertools.combinations(range(n),k):
            x = "".join("1" if j in inds else "0" for j in range(n))
            assert potential(x[:-1]) ^ potential(x[1:]) == g(x)
    return dict(sorted(Counter(x.count("1") for x in labels).items()))


if __name__ == "__main__":
    for n in map(int,sys.argv[1:]):
        print(n,check(n),flush=True)
