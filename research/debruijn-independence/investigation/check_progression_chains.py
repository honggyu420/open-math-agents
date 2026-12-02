"""Verify leaders on all triples and all progression necklaces at prime circumference."""

import argparse


def gaps(m, points):
    return tuple((b - a) % m for a, b in zip(points, points[1:] + points[:1]))


def feasible(g):
    return min(g) >= 3 and all(x % 2 == 1 for x in g)


def check(m):
    if m < 5 or any(m % d == 0 for d in range(2, int(m**0.5) + 1)):
        raise ValueError("expected prime circumference at least five")
    active = set()
    classes = 0

    def add(g, leader):
        nonlocal classes
        classes += 1
        k = len(g)
        roots = [g[i:] + g[:i] for i in range(k)]
        one = [(leader - i) % k % 2 for i in range(k)]
        active.update(u for u, bit in zip(roots, one) if bit)
        if k <= 5:
            scores = [sum(u[::2]) - sum(u[1::2]) for u in roots]
            assert not any(bit and s == max(scores) for bit, s in zip(one, scores))

    for a in range(3, m - 5, 2):
        for b in range(3, m - a - 2, 2):
            g = (a, b, m - a - b)
            if g == min(g, g[1:] + g[:1], g[2:] + g[:2]):
                scores = (0, 3 * a - m, 3 * (a + b) - 2 * m)
                add(g, scores.index(min(scores)))

    for r in range(1, (m + 1) // 2):
        take_first = True
        for k in range(5, m // 3 + 1, 2):
            sites = sorted(i * r % m for i in range(k))
            g = gaps(m, sites)
            if not feasible(g):
                continue
            if k == 5:
                if 4 * r < m:
                    take_first = g[-1] < g[0]
                else:
                    assert 3 * r > m
                    take_first = g[0] > g[1]
            winner = 0 if take_first else (k - 1) * r % m
            add(g, sites.index(winner))

    for g in active:
        total = g[0] + g[-1]
        for a in range(3, total - 2, 2):
            assert (*g[1:-1], a, total - a) not in active
        assert (*g[1:-2], g[0] + g[-2] + g[-1]) not in active
    return classes, len(active)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="+")
    for prime in parser.parse_args().prime:
        print(prime, *check(prime))
