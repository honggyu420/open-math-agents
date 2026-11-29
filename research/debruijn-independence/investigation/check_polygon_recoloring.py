"""Check the local sign counts and angular coefficient in polygon-recoloring.md.

The radii here strictly interpolate between neighboring geometric thresholds;
actual word counts and full graph checks are provided by eligible_orbits.py.
"""
from fractions import Fraction
from itertools import product
from math import cos, pi, sin


def check_sector(n, center, offset):
    delta = pi / n
    bound = 2 * sin(delta)
    distances = (0, offset, 1 - offset, 1 + offset, 2 - offset)
    thresholds = [bound / cos(t * delta) for t in distances]
    observed = []
    for left, right in zip(thresholds, thresholds[1:]):
        radius = (left + right) / 2
        scores = [radius * (-1) ** j * cos((j - center - offset) * delta)
                  for j in range(2 * n)]
        offenders = [j for j, score in enumerate(scores[:n]) if abs(score) > bound]
        indices = sorted({(j + shift) % n for j in offenders for shift in (-1, 1)})
        count = 0
        for values in product((-1, 1), repeat=len(indices)):
            letters = [1] * n
            for index, value in zip(indices, values):
                letters[index] = value
            letters += [-v for v in letters]
            if all(a * scores[j - 1] < bound and a * scores[(j + 1) % (2 * n)] > -bound
                   for j, a in enumerate(letters)):
                count += 1
        observed.append(Fraction(count, 2 ** len(indices)))
    expected = [Fraction(1), Fraction(1, 4), Fraction(1, 16), Fraction(0)]
    if observed != expected:
        raise ValueError((n, center, offset, observed))


if __name__ == '__main__':
    for order in (8, 14, 28, 30, 62):
        for center in range(order):
            for offset in (1/8, 3/8):
                check_sector(order, center, offset)
    mean_u, mean_u2 = Fraction(1, 4), Fraction(1, 12)
    coefficient = mean_u2 + (1 - 2 * mean_u) / 4 + 4 * mean_u / 16
    if coefficient != Fraction(13, 48):
        raise ValueError(coefficient)
    print(f'sector weights 1, 1/4, 1/16, 0; weighted angular coefficient {coefficient}')
