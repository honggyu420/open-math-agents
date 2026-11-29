"""Verify the ballot construction on all words and rotation circles at small orders."""
import argparse
from functools import lru_cache
from itertools import product
from math import comb


@lru_cache(maxsize=None)
def signature(word):
    height = minimum = 0
    for bit in word:
        height += 1 if bit else -1
        minimum = min(minimum, height)
    return -minimum, height - minimum


def marked(word):
    return (word[0] == 1 and signature(word[1:])[0] == 0
            or word[-1] == 0 and signature(word[:-1])[1] == 0)


def circles(length):
    seen = set()
    for word in product(range(2), repeat=length):
        if word in seen:
            continue
        orbit = []
        while word not in seen:
            seen.add(word)
            orbit.append(word)
            word = word[1:] + word[:1]
        yield orbit


def check(n):
    count = size = 0
    for orbit in circles(n):
        keeps = [not marked(w) for w in orbit]
        bits = [signature(w)[0] % 2 for w in orbit]
        assert sum(keeps) == 2 * sum(bits)
        size += sum(keeps)
        count += sum(bits)
        for w, keep, bit in zip(orbit, keeps, bits):
            left = signature(w[:-1])[0] % 2
            right = signature(w[1:])[0] % 2
            assert (left != right) == keep
            assert bool(bit) == (left == 1 and right == 0)
            for last in (0, 1):
                y = w[1:] + (last,)
                if not marked(w) and not marked(y):
                    assert bit != signature(y)[0] % 2
                if bit:
                    assert signature(y)[0] % 2 == 0
        if not all(keeps):
            gaps = [j for j, keep in enumerate(keeps) if not keep]
            assert all((b-a) % 2 == 1 for a, b in zip(gaps, gaps[1:]+[gaps[0]+len(orbit)]))
    assert size == 2**n - comb(n, n//2) == 2 * count
    for orbit in circles(n+1):
        w = orbit[0]
        d = len(orbit)
        r = abs(2*sum(w[:d]) - d)
        assert sum(marked(v[:-1]) for v in orbit) == r
        assert sum(signature(v[:-1])[0] % 2 for v in orbit) == (d-r)//2
    for b in range(2, n, 2):
        u = (1,)*(b-1) + (1, 0)*((n-b)//2)
        assert (1,)+u != u+(1,)
        assert signature((1,)+u) == signature(u+(1,)) == (0, b)
    signature.cache_clear()
    print(f'order {n}: {size} remaining vertices, independence number {count}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='*', type=int, default=[4, 6, 8, 10, 12])
    for order in parser.parse_args().orders:
        if order < 4 or order % 2:
            parser.error('orders must be even and at least four')
        check(order)
