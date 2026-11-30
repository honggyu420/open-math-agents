"""Check the quadratic bulk coloring and its forced shell paths."""
from math import comb
from collections import Counter


def check(n):
    full = (1 << n) - 1

    def tau(w):
        return (w >> 1) | ((1 ^ (w & 1)) << (n-1))

    def signs(w):
        # Bit one represents a minus in the bond vector.
        return (w ^ tau(w) ^ (full // 3 * 2)) & full

    def score(w):
        return n - 2*bin(signs(w)).count('1')

    def color(w):
        return n-2 > 2*bin(signs(w) & (full ^ (1 | (1 << (n-1))))).count('1')

    positive = {w for w in range(1 << n) if score(w) >= 6}
    seen = {min(positive)}
    stack = list(seen)
    while stack:
        w = stack.pop()
        for j in range(n):
            z = w ^ (1 << j)
            if z in positive and z not in seen:
                seen.add(z)
                stack.append(z)
    assert seen == positive
    assert 2*len(positive) + 4*comb(n,n//2-1) == (1 << n)
    used = Counter()
    marked = set()
    for w in range(1 << n):
        s = score(w)
        assert score(tau(w)) == -s and color(w) == color(w ^ 1)
        if abs(s) >= 6:
            assert color(w) != color(tau(w))
        if s != 2 or signs(w) & ((1 << (n-1)) | 31) != 6:
            continue
        assert w >> 1 not in marked
        marked.add(w >> 1)
        assert score(w ^ 1) == -2
        for start, length, target in [(w,2,6),(w ^ 1,4,-6)]:
            x = start
            for _ in range(length):
                used[x] += 1
                x = tau(x)
            assert score(x ^ 1) == target
    assert len(marked) == 2*comb(n-6,n//2-3)
    assert max(used.values()) <= 4
    print(f'n={n}, bulk words={2*len(positive)}, forced path pairs={len(marked)}')


if __name__ == '__main__':
    for n in (12,14,16,18):
        check(n)
