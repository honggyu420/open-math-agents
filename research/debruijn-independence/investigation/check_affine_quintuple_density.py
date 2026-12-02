"""Verify the two counting constants and the finite forced five-mark families."""

import argparse
from fractions import Fraction as F
from itertools import product
from math import comb
from check_affine_crossings import coordinates, rotations, scores


def simpson(fn, a, b):
    return (b - a) * (fn(a) + 4 * fn((a + b)/2) + fn(b)) / 6


def constants():
    def f(v):
        return -v*v + 3*v - F(3, 2) if v <= 2 else (3-v)**2/2

    vol = simpson(lambda s: (3*s-5)*f(s), F(5, 3), F(2))
    vol += simpson(lambda s: (3-s)*f(s), F(2), F(3))
    assert vol * F(1920, 10000) == F(29, 675)

    def primitive(v):
        return sum((-1)**j * comb(3, j) * max(F(0), v-j)**4 for j in range(4))/24

    vol = primitive(F(7, 3)) - primitive(F(5, 3))
    assert vol * F(1920, 10000) == F(353, 3375)


def check(m):
    if m < 5 or any(m % d == 0 for d in range(2, int(m**0.5) + 1)):
        raise ValueError("expected prime circumference at least five")
    both = [set(), set()]
    small = range(3, (m + 4) // 5, 2)
    for x, y, z in product(small, repeat=3):
        s = x + y + z
        for b in range(3, m-s-2, 2):
            t = m-s-b
            if 5 * min(b, t) <= m:
                continue
            g = (x,y,z,b,t)
            upper = scores(m, coordinates(g))
            assert upper.index(min(upper)) == 3 and upper.index(max(upper)) == 0
            lower = scores(m, coordinates((b,t,s)))
            for side, extremum in enumerate((min(lower), max(lower))):
                forced = lower.index(extremum) == 1
                cut = 3*b < m < 3*t if side == 0 else 3*t < m < 3*b
                assert forced == cut
                if forced:
                    key = min(rotations(g))
                    assert key not in both[side]
                    both[side].add(key)
    assert len(both[0]) == len(both[1])
    return len(both[0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="+")
    constants()
    for prime in parser.parse_args().prime:
        print(prime, check(prime), flush=True)
