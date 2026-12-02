"""Compare physical endpoint demands against the two rewrites on rooted odd gaps."""

import argparse
import itertools


def compositions(total, parts):
    for cuts in itertools.combinations(range(total + parts - 1), parts - 1):
        bounds = (-1, *cuts, total + parts - 1)
        yield tuple(b - a - 1 for a, b in zip(bounds, bounds[1:]))


def rooted_gaps(m, points, site):
    i = points.index(site)
    clockwise = points[i:] + points[:i]
    return tuple((y - x) % m or m for x, y in
                 zip(clockwise, clockwise[1:] + clockwise[:1]))


def compare(m):
    if m < 5 or any(m % d == 0 for d in range(2, int(m**0.5) + 1)):
        raise ValueError("expected prime circumference at least five")
    roots = {(m,)}
    for k in range(3, m // 3 + 1, 2):
        for extra in compositions((m - 3 * k) // 2, k):
            roots.add(tuple(3 + 2 * x for x in extra))

    def add(edges, u, v):
        if len(u) > 1 and len(v) > 1:
            edges.add((min(u, v), max(u, v)))

    physical = set()
    for g in roots:
        add(physical, g, g[1:] + g[:1])
    for k in range(2, (m + 1) // 3 + 1, 2):
        for extra in compositions((m - 3 * k + 1) // 2, k):
            gaps = tuple(3 + 2 * x - (i == 0) for i, x in enumerate(extra))
            marks = tuple(itertools.accumulate((0, *gaps[:-1])))
            p, q = marks[:2]
            left = [rooted_gaps(m, marks[1:], q)]
            right = [rooted_gaps(m, marks[:1] + marks[2:], marks[2 % k])]
            for insertion in range(3, q - 2, 2):
                upper = (p, insertion, *marks[1:])
                left.append(rooted_gaps(m, upper, q))
                right.append(rooted_gaps(m, upper, insertion))
            for u, v in itertools.product(left, right):
                add(physical, u, v)

    rewrites = set()
    for g in roots:
        if len(g) < 3:
            continue
        total = g[0] + g[-1]
        for a in range(3, total - 2, 2):
            add(rewrites, g, (*g[1:-1], a, total - a))
        add(rewrites, g, (*g[1:-2], g[-2] + g[-1] + g[0]))
    assert physical == rewrites, (m, next(iter(physical ^ rewrites)))
    return len(roots), len(physical), sum(u == v for u, v in physical)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="+")
    for prime in parser.parse_args().prime:
        print(prime, *compare(prime))
