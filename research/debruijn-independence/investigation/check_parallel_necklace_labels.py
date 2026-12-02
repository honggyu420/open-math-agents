"""Check arithmetic-progression parallel labels and distinct small sharp partners."""

from collections import Counter
from math import gcd, isqrt

from check_matching_run_recursion import RunRecursion
from check_necklace_holes import partitions


def check(n):
    m = n + 1
    _, ids = partitions(n)
    endpoints = list(zip(*ids))
    counts = Counter(endpoints)
    ambiguous = {w for w, uv in enumerate(endpoints) if counts[uv] > 1}
    exact = sum((m // gcd(m, s) - 2) * (1 << (gcd(m, s) - 1)) for s in range(1, m))
    assert len(ambiguous) == exact
    predicted = set()
    for s in range(1, m):
        g = gcd(m, s)
        for pattern in range(1 << (g - 1)):
            outside = [j for j in range(1, m) if j % g and (pattern >> (j % g - 1)) & 1]
            word = sum(1 << (m - 1 - j) for j in outside)
            for a in range(1, m // g - 1):
                position = (a * s) % m
                word |= 1 << (m - 1 - position)
                assert word not in predicted
                predicted.add(word)
    assert predicted == ambiguous
    assert all(counts[endpoints[w]] == 2 for w in predicted)
    prime = all(m % p for p in range(2, isqrt(m) + 1))
    if prime:
        assert len(ambiguous) == (m - 1) * (m - 2)
    if n == 4:
        k = n - 1
        size = 1 << k
        for a in range(1, 1 << size):
            cut = {w for w in range(1 << n) if ((a >> (w // 2)) ^ (a >> (w % size))) & 1}
            if len(cut) == 2:
                assert cut in ({1, 1 << k}, {(1 << n) - 2, (1 << k) - 1})
    if n <= 8:
        seen = set()
        for matching in RunRecursion(n).generate():
            pairs = []
            while matching:
                bit = matching & -matching
                w = bit.bit_length() - 1
                pairs.append(endpoints[w])
                matching -= bit
            key = tuple(sorted(pairs))
            assert key not in seen
            seen.add(key)
        print(f'n={n} distinct integrating partner sets={len(seen)}')
    print(f'm={m} ambiguous labels={len(ambiguous)}')


if __name__ == '__main__':
    for n in range(4, 19, 2):
        check(n)
