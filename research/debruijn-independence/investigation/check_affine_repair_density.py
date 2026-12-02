"""Check both endpoints of the bad six-gap injection against physical affine scores."""

import argparse
from check_affine_crossings import coordinates, necklaces, physical_conflicts, rebase, scores


def check(m):
    if m < 5 or any(m % d == 0 for d in range(2, int(m**0.5) + 1)):
        raise ValueError("expected prime circumference at least five")
    base_m = m - 22
    uppers, lowers = set(), set()
    for base in necklaces(base_m):
        u = len(base)
        if not (11 * u <= 2 * base_m <= 13 * u) or m <= 5 * (u + 6):
            continue
        g = rebase(base_m, base)
        upper = g + (3, 3, 7, 3, 3, 3)
        xs = coordinates(upper)
        first = scores(m, xs)
        assert first.index(min(first)) == 0 and u + 4 in physical_conflicts(m, upper)
        smaller = xs[:u + 4]
        second = scores(m, smaller)
        assert second.index(min(second)) == u + 2
        small_gaps = tuple((b - a) % m for a, b in zip(smaller, smaller[1:] + smaller[:1]))
        lower = rebase(m, small_gaps)
        assert lower == (7, 9) + g + (3, 3)
        assert upper not in uppers and lower not in lowers
        uppers.add(upper)
        lowers.add(lower)
    return len(uppers), len(uppers & lowers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="+")
    for prime in parser.parse_args().prime:
        print(prime, *check(prime))
