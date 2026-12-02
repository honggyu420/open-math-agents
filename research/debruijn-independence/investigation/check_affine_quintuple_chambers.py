"""Exhaust the local quintuple rank choices and audit the published construction."""

from collections import Counter
from itertools import product
from check_prime_selector_five_table import pure_winners


def admissible(sites, take_maximum):
    circumference = 75
    children = []
    for j in range(5):
        survivor = (j + 1) % 5
        remaining = [i for i in range(5) if i not in ((j - 1) % 5, j)]
        scores = [3 * sites[i] - rank * circumference for rank, i in enumerate(remaining)]
        assert len(set(scores)) == 3
        child = scores.index(max(scores) if take_maximum else min(scores))
        children.append((child - remaining.index(survivor)) % 3 % 2)
    return [t for t in range(5) if all(not bit or (t-j) % 5 % 2 == 0
                                        for j, bit in enumerate(children))]


def check():
    nearest = [Counter(), Counter()]
    constructed = Counter()
    for bins in product(range(15), repeat=4):
        sites = (0, *sorted(5 * b + i + 1 for i, b in enumerate(bins)))
        upper = [5 * x - 75 * i for i, x in enumerate(sites)]
        assert len(set(upper)) == 5
        order = sorted(range(5), key=upper.__getitem__)
        for use_max in (False, True):
            allowed = admissible(sites, use_max)
            ranks = [order.index(t) for t in allowed]
            nearest[use_max][min(min(r, 4 - r) for r in ranks)] += 1
            if use_max:
                leaders = pure_winners(75, sites)
                assert len(leaders) == 1 and leaders[0] in allowed
                constructed[order.index(leaders[0])] += 1
    assert nearest == [Counter({0: 44235, 1: 6390})] * 2
    assert constructed == Counter(dict(enumerate((20, 6390, 13285, 11305, 19625))))
    print("Local distance to an extremum:", dict(nearest[0]), dict(nearest[1]))
    print("Constructed affine rank:", sorted(constructed.items()))


if __name__ == "__main__":
    check()
