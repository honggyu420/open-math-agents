"""Check affine-minimum crossing obstructions and the six-gap injection."""

import argparse
import itertools


def rotations(g):
    return [g[i:] + g[:i] for i in range(len(g))]


def necklaces(m):
    for k in range(1, m // 3 + 1, 2):
        slack = (m - 3 * k) // 2
        for bars in itertools.combinations(range(slack + k - 1), k - 1):
            bounds = (-1, *bars, slack + k - 1)
            g = tuple(3 + 2 * (b - a - 1) for a, b in zip(bounds, bounds[1:]))
            if g == min(rotations(g)):
                yield g


def coordinates(g):
    return list(itertools.accumulate((0, *g[:-1])))


def scores(m, xs):
    return [len(xs) * x - m * i for i, x in enumerate(xs)]


def rebase(m, g):
    values = scores(m, coordinates(g))
    rootings = rotations(g)
    return min(rootings[i] for i, v in enumerate(values) if v == min(values))


def prefix_conflicts(m, g):
    k = len(g)
    xs = coordinates(g)
    t = [(k - 2) * x - m * i for i, x in enumerate(xs)]
    best = 0
    bad = set()
    for i in range(1, k - 2):
        if t[i] < t[best]:
            best = i
        if i % 2 == 0 and best % 2:
            bad.add(i + 1)
    return bad


def physical_conflicts(m, g):
    k = len(g)
    bad = set()
    if k < 5:
        return bad
    xs = coordinates(g)
    for r in range(k):
        first, second = r, (r + 1) % k
        upper_phase = (-second) % k % 2
        if not upper_phase:
            continue
        q = (r + 2) % k
        lower = [x for i, x in enumerate(xs) if i not in (first, second)]
        values = scores(m, lower)
        t = values.index(min(values))
        lower_phase = (t - lower.index(xs[q])) % len(lower) % 2
        if lower_phase:
            bad.add(r)
    return bad


def check(m):
    if m < 5 or any(m % d == 0 for d in range(2, int(m**0.5) + 1)):
        raise ValueError("expected prime circumference at least five")
    safe = set()
    total = 0
    for g in necklaces(m):
        total += 1
        u = rebase(m, g)
        first = prefix_conflicts(m, u)
        second = physical_conflicts(m, u)
        assert first == second, (m, g, first, second)
        if not first:
            safe.add(u)
    images = set()
    for fives in range(3):
        base_m = m - 18 - 2 * fives
        for base in necklaces(base_m):
            if 2 * base_m < 11 * len(base) or m <= 5 * (len(base) + 6):
                continue
            root = rebase(base_m, base)
            for places in itertools.combinations(range(6), fives):
                tail = tuple(5 if i in places else 3 for i in range(6))
                image = root + tail
                assert image in safe and image not in images
                assert min(rotations(image[:-6])) == base
                images.add(image)
    return total, len(safe), len(images)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="+")
    for prime in parser.parse_args().prime:
        print(prime, *check(prime))
