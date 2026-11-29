"""Verify the inverse-minor calculation and exhibit unconstrained matchings."""
from fractions import Fraction
from itertools import product


def necklace(s):
    return min(s[i:] + s[:i] for i in range(len(s)))


def check(m):
    n = m - 1
    k = {1: Fraction(1, m)}
    for d in range(2, m, 2):
        k[d+1] = -k[d-1] * d / (m-d)
    odd = ['1'*m, '1'*(m-2)+'00']
    even = ['0'*m, '0'*(m-2)+'11']
    def entry(x, y):
        rotations = {y[i:] + y[:i] for i in range(m)}
        return sum(k[sum(a != b for a, b in zip(x, t))] for t in rotations)
    aa, ab = (entry(even[0], y) for y in odd)
    ba, bb = (entry(even[1], y) for y in odd)
    det = aa*bb - ab*ba
    assert det == k[m]**2 * m*(m-2)/(m-1)**2 and det > 0
    omitted = {necklace(x) for x in even+odd}
    adj = {}
    for digits in product("01", repeat=n):
        x = ''.join(digits)
        if x == ''.join(sorted(x)) and '0' in x and '1' in x:
            continue
        p = str(x.count('1') % 2)
        a, b = necklace(x+p), necklace(x+str(1-int(p)))
        if a not in omitted and b not in omitted:
            adj.setdefault(a, {})[b] = x
    mate = {}
    def augment(a, seen):
        for b in adj[a]:
            if b in seen:
                continue
            seen.add(b)
            if b not in mate or augment(mate[b], seen):
                mate[b] = a
                return True
        return False
    for a in adj:
        assert augment(a, set())
    all_nodes = {necklace(''.join(x)) for x in product('01', repeat=m)}
    assert omitted | set(mate) | set(mate.values()) == all_nodes
    assert 2*len(mate) == len(all_nodes)-4
    print(f'm={m}, inverse minor {det}, matched pairs {len(mate)}')


if __name__ == '__main__':
    for m in (5, 7, 9, 11, 13):
        check(m)
