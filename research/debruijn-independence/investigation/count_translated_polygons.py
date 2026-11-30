"""Count the central signed words for the disk and polygon by a planar tree."""

import argparse
from operator import itemgetter

from low_amplitude import coefficient_grid, signed_sums


def build(points, depth=0):
    if len(points) <= 8:
        children = None
    else:
        points.sort(key=itemgetter(depth % 2))
        half = len(points) // 2
        children = (build(points[:half], depth + 1),
                    build(points[half:], depth + 1))
    xx, yy = zip(*points)
    return (min(xx), max(xx), min(yy), max(yy), len(points),
            children, None if children else points)


def count(n):
    if n < 2 or n % 2:
        raise ValueError('choose a positive even order')
    # Same scaled coordinates and algebraic separation as the full checker.
    M = (2 * n + 8)**2 + 1
    scale = 1000 * (n + 1)**5 * M**n
    normals = coefficient_grid(n, scale)
    unit = normals[0][0]
    radial_error = 4 * n
    inner_squared = (unit - radial_error)**2
    outer_squared = (unit + radial_error)**2
    # sec(pi/(2n)) <= 1+2/n^2 for n>=2; cos x >= 1-x^2/2 suffices.
    bound_squared = (unit + (2 * unit + n*n - 1) // (n*n) + radial_error)**2
    side_cutoff = unit**2 - 32 * (n + 1) * unit
    left, right = (signed_sums(h) for h in
                   (normals[:n//2], normals[n//2:]))
    tree = build(right)
    disk = polygon = 0
    for x, y in left:
        stack = [tree]
        while stack:
            x0, x1, y0, y1, size, children, points = stack.pop()
            x0 += x
            x1 += x
            y0 += y
            y1 += y
            close_x = max(x0, -x1, 0)
            close_y = max(y0, -y1, 0)
            if close_x**2 + close_y**2 > bound_squared:
                continue
            if max(-x0, x1)**2 + max(-y0, y1)**2 < inner_squared:
                disk += size
                polygon += size
                continue
            if children:
                stack.extend(children)
                continue
            for dx, dy in points:
                a, b = x + dx, y + dy
                r2 = a*a + b*b
                if r2 < inner_squared:
                    disk += 1
                    polygon += 1
                    continue
                assert r2 > outer_squared
                if r2 <= bound_squared and all(abs(a*u + b*v) < side_cutoff
                                               for u, v in normals):
                    polygon += 1
    base = (n - 1) * (1 << n)
    assert (base + disk) % (2*n) == (base + polygon) % (2*n) == 0
    print(f'n={n} disk={disk} polygon={polygon} '
          f'disk_cut={(base + disk)//(2*n)} '
          f'polygon_cut={(base + polygon)//(2*n)}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='+')
    for order in parser.parse_args().orders:
        count(order)
