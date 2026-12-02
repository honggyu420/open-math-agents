"""Compare all constraints internal to a pure necklace with its progression formula."""
import argparse
from collections import Counter
from itertools import chain

from check_skeleton_lift import records
from skeleton_lift import coordinates


def gaps(m, sites):
    cyclic = sites[1:] + sites[:1]
    return tuple((b-a) % m or m for a, b in zip(sites, cyclic))


def allowed_endpoints(m, pure, leader):
    """All possible endpoint choices on every incident skeleton facet."""
    constraints = {}
    for i, j in enumerate(pure):
        if j == leader:
            continue
        facet = pure[:i] + pure[i+1:]
        endpoints = (pure[i-1], pure[(i+1) % len(pure)])
        constraints[facet] = {b for b in endpoints if (b-j) % m % 2 == (leader-j) % m % 2}
    # An almost-pure supermask is formed by splitting one odd gap into an even
    # and an odd gap. Removing its inserted endpoint recovers the known pure set.
    occupied = set(pure)
    for j in range(m):
        if any((j+d) % m in occupied for d in (-1, 0, 1)):
            continue
        facet = tuple(sorted((*pure, j)))
        gs = gaps(m, facet)
        i = next(i for i, g in enumerate(gs) if g % 2 == 0)
        ends = (facet[i], facet[(i+1) % len(facet)])
        other, = [x for x in ends if x != j]
        choices = {j}
        if (other-j) % m % 2 == (leader-j) % m % 2:
            choices.add(other)
        constraints[facet] = choices
    return constraints


def physical(m, s):
    good = set()
    for t in s:
        common = {}
        for facet, permitted in allowed_endpoints(m, s, t).items():
            gs = gaps(m, facet)
            root = next(i for i, g in enumerate(gs) if g % 2 == 0)
            key = gs[root:] + gs[:root]
            ends = (facet[root], facet[(root+1) % len(facet)])
            allowed = {i for i, e in enumerate(ends) if e in permitted}
            common[key] = common.get(key, {0, 1}) & allowed
        if all(common.values()):
            good.add(t)
    return good


def predicted(m, s):
    marks = set(s)
    for r in range(1, m, 2):
        leaving = marks - {(x+r) % m for x in marks}
        if len(leaving) != 1:
            continue
        a, = leaving
        order = [(a+h*r) % m for h in range(len(s))]
        assert set(order) == marks
        interior = (order[h] for h in range(1, len(s)-1)
                    if (h*r) % m + r >= m)
        admissible = set(chain([order[0], order[-1]], interior))
        assert len(admissible) == 2+(len(s)-1)*r//m
        return admissible, True
    return marks, False


def audit(m):
    counts = Counter()
    for g in records(m):
        if len(g) < 3 or g[0] % 2 == 0:
            continue
        s = coordinates(g)
        eligible, progression = predicted(m, s)
        actual = physical(m, s)
        assert eligible == actual, (m, s, eligible, actual)
        counts["pure"] += 1
        counts["progressions"] += int(progression)
        counts["excluded ranks"] += len(s)-len(eligible)
    print(m, dict(counts), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="+")
    for m in parser.parse_args().primes:
        if m < 5 or any(m % a == 0 for a in range(2, int(m**0.5)+1)):
            parser.error("circumferences must be odd primes")
        audit(m)
