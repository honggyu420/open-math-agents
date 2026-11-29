"""Compute the unavoidable loss of a nonempty-descent-mask rule at odd length m."""
import argparse
from math import gcd


def loss(m):
    if m < 3 or not m % 2:
        raise ValueError("m must be odd and at least 3")
    total = 0
    for d in range(1, m):
        if m % d:
            continue
        t = m // d
        weights = [0, 0] + [(j-1)**t for j in range(2, d+1)]
        trace = [0] * (d+1)
        for k in range(2, d+1):
            trace[k] = k * weights[k] + sum(weights[j] * trace[k-j] for j in range(2, k))
        rotations = sum(gcd(i, t) == 1 for i in range(1, t+1))
        total += rotations * (2 + trace[d] - (1 << d))
    if total % (4*m):
        raise ArithmeticError("nonintegral deficit")
    return total // (4*m)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lengths", nargs="+", type=int)
    for length in parser.parse_args().lengths:
        print(length, loss(length))
