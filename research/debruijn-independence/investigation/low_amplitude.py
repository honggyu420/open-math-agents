"""Count certified low-amplitude signed words without enumerating all words."""

import argparse
from collections import defaultdict
from fractions import Fraction


def chebyshev_sign(degree, point):
    """Sign of U_degree(point/2) by its three-term recurrence."""
    a, b = point.numerator, point.denominator
    previous, current = 0, 1
    for _ in range(degree):
        previous, current = current, a * current - b * b * previous
    return (current > 0) - (current < 0)


def coefficient_grid(n, scale):
    """Integer approximations to scale * (cos(j theta),sin(j theta))/sin(pi/n).

    The error per coordinate is below two units. Indeed, for -2 <= t <= 2
    the Chebyshev derivative bound in the accompanying proof gives
    |(U_k(t/2))'| < 4**n for 0 <= k < n.
    """
    lo = Fraction(-2)
    hi = lo + Fraction(16, n * n)
    while (hi - lo) * scale * 4**n >= 1:
        mid = (lo + hi) / 2
        direction = (-1)**(n - 1) * chebyshev_sign(n - 1, mid)
        if direction > 0:
            lo = mid
        elif direction < 0:
            hi = mid
        else:
            lo = hi = mid
    midpoint = (lo + hi) / 2
    sin_values = [0]
    previous, current = Fraction(0), Fraction(1)
    for _ in range(1, n):
        sin_values.append((scale * current).__floor__())
        previous, current = current, midpoint * current - previous
    coefficients = []
    for j in range(n):
        k = abs(n // 2 - j)
        sign = (1 if j < n // 2 else -1) * (-1)**(j + k + 1)
        coefficients.append((sign * sin_values[k], sin_values[j]))
    return coefficients


def signed_sums(coefficients):
    sums = [(0, 0)]
    for a, b in coefficients:
        sums = [(x - a, y - b) for x, y in sums] + [
            (x + a, y + b) for x, y in sums]
    return sums


def count(n, precision):
    if n < 6 or n % 2:
        raise ValueError('choose an even order of at least six')
    scale = 1 << precision
    error = 3 * n  # Euclidean error <= sqrt(2) * 2n.
    if error >= scale:
        raise ValueError('choose a higher precision')
    coefficients = coefficient_grid(n, scale)
    left, right = (signed_sums(half) for half in
                   (coefficients[:n // 2], coefficients[n // 2:]))
    cells = defaultdict(list)
    for a, b in right:
        cells[a // scale, b // scale].append((a, b))
    sure = uncertain = 0
    threshold = 2 * scale
    lower = (threshold - error)**2
    upper = (threshold + error)**2
    for a, b in left:
        # Only points within the upper radius can affect either counter.
        for i in range((-a-threshold-error)//scale, (-a+threshold+error)//scale+1):
            for j in range((-b-threshold-error)//scale, (-b+threshold+error)//scale+1):
                for x, y in cells.get((i, j), ()):
                    radius = (a+x)**2 + (b+y)**2
                    if radius < lower:
                        sure += 1
                    elif radius <= upper:
                        uncertain += 1
    return sure, uncertain


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='+', type=int)
    parser.add_argument('--precision', default=36, type=int)
    args = parser.parse_args()
    for n in args.orders:
        inside, uncertain = count(n, args.precision)
        print(f'n={n} inside={inside} undecided={uncertain} '
              f'lower_bound={((n-1)*(1<<n)+inside+2*n-1)//(2*n)}',
              flush=True)
