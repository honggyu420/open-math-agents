"""Check sliding-window interlacing directly on a compatible physical selector."""

import argparse
from functools import cache
from itertools import accumulate, combinations
from math import gcd
from seven_selector import choose


@cache
def leader(m, window):
    return choose(m, window)


def interval_check(m, g):
    sites = tuple(accumulate((0, *g[:-1])))
    k = len(sites)
    prev = None
    for length in range(3, min(7, k-2) + 1, 2):
        flags = []
        for i in range(k):
            window = tuple(sites[(i+j) % k] for j in range(length))
            result = leader(m, tuple(sorted(window)))
            if window.index(result) % 2:
                flags.append(i)
        assert all((i+1) % k not in flags for i in flags)
        if prev is not None:
            assert len(prev) <= len(flags)
            if len(prev) >= 2:
                for i, a in enumerate(prev):
                    delta = (prev[(i+1) % len(prev)]-a) % k
                    assert any((a+j) % k in flags for j in range(delta-1))
        prev = flags


def check(m, limit):
    assert gcd(m, 105) == 1
    total = 0
    for k in range(7, m // 3 + 1, 2):
        extra = (m - 3*k) // 2
        count = 0
        for bars in combinations(range(extra+k-1), k-1):
            bounds = (-1, *bars, extra+k-1)
            g = tuple(3 + 2*(b-a-1) for a, b in zip(bounds, bounds[1:]))
            if any(g[i:]+g[:i] < g for i in range(1, k)):
                continue
            interval_check(m, g)
            count += 1
            if limit and count >= limit:
                break
        total += count
    return total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="+")
    parser.add_argument("--limit", type=int, default=0, help="maximum checked per size")
    args = parser.parse_args()
    for prime in args.prime:
        print(prime, check(prime, args.limit), flush=True)
