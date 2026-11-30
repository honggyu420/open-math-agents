"""Verify every context, orbit, and cut arc for the translated unit disks."""

import argparse

from low_amplitude import coefficient_grid, signed_sums


def polygon_member(x, y, unit, normals, n):
    # Both factors in each product are scaled by scale/sin(pi/n). After
    # division by unit squared each is a projection onto a unit normal.
    # Scaled errors are at most O(n*unit). A nonzero distance to a side
    # is at least (4n+18)**(1-n)/2 by taking the algebraic norm of twice
    # the projection minus or plus 2. The chosen scale separates all
    # nonzero values from zero with room for the coordinate errors.
    threshold = unit * unit
    error = 32 * (n + 1) * unit
    for a, b in normals:
        v = abs(a * x + b * y)
        if v >= threshold - error:
            return False
    return True


def classify(x, y, unit, n, normals):
    # Coefficients approximate each scaled coordinate to <2 integer units.
    # `unit` has the same accuracy for the scaled radius 1. The true nearest
    # center is within one of the approximate nearest center for this scale.
    nearest = (x + unit) // (2 * unit)
    assert 2 * abs(nearest) <= n + 2
    error = 16 * (n + 1)
    for k in (nearest, nearest - 1, nearest + 1):
        shifted = x - 2 * k * unit
        if normals:
            if polygon_member(shifted, y, unit, normals, n):
                return k, None
            continue
        radius_squared = shifted ** 2 + y * y
        if radius_squared < (unit - error) ** 2:
            return k, None
        assert radius_squared > (unit + error) ** 2
    # If Z-bar(Z) is nonzero its algebraic norm is a nonzero integer and
    # each conjugate has modulus <=2n. At this scale even the smallest
    # possible nonzero imaginary coordinate has magnitude greater than 4n.
    return None, int(y > 2 * n)


def check(n, polygon):
    if n < 2 or n % 2:
        raise ValueError('the order must be positive and even')
    # D=(Z-2k)(bar(Z)-2k)-1 is nonzero at every tested center. Conjugates
    # have modulus < M and the algebraic degree is <=phi(2n)<=n. Therefore
    # |D| >= M**(1-n). Divide by |Z-2k|+1 to bound the radial separation.
    M = (2 * n + 8)**2 + 1
    scale = 1000 * (n + 1)**5 * M**n
    coefficients = coefficient_grid(n, scale)
    unit = coefficients[0][0]
    assert unit > 0
    half = n // 2
    left = signed_sums(coefficients[:half])
    right = signed_sums(coefficients[half:])
    words = 1 << n
    contexts = words // 2
    colors = bytearray([2]) * contexts
    central = bytearray(words)
    for high, (x1, y1) in enumerate(right):
        for low, (x0, y0) in enumerate(left):
            w = (high << half) + low
            k, fallback = classify(x0 + x1, y0 + y1, unit, n,
                                   coefficients if polygon else None)
            central[w] = k == 0
            c = fallback if k is None else (bin(w).count("1") + k) % 2
            suffix = w >> 1
            assert colors[suffix] in (c, 2)
            colors[suffix] = c
    visited = bytearray(words)
    for w in range(words):
        if visited[w]:
            continue
        u = w
        length = equal = 0
        while not visited[u]:
            assert central[u] == central[w]
            visited[u] = 1
            length += 1
            equal += colors[u >> 1] == colors[u % contexts]
            u = (u >> 1) | ((1 ^ (u & 1)) << (n - 1))
        assert u == w and (central[w] or length == 2 * n)
        assert equal == (0 if central[w] else 2)
    K = sum(central)
    size = sum(colors[w % contexts] == 0 and colors[w >> 1] == 1
               for w in range(words))
    assert 2 * n * size == (n - 1) * words + K
    shape = 'polygon' if polygon else 'disk'
    print(f'{shape} n={n} central={K} L={size}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='*', default=range(2, 21, 2))
    parser.add_argument('--polygon', action='store_true',
                        help='use regular polygons in place of open disks')
    args = parser.parse_args()
    for order in args.orders:
        check(order, args.polygon)
