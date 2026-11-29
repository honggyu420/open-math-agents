"""Count binary odd necklaces' labeled words in the disk of radius 2 tan(pi/(2m))."""
import argparse
from collections import defaultdict

from low_amplitude import coefficient_grid


def subset_sums(vectors):
    points = [(0, 0)]
    for a, b in vectors:
        points += [(x+a, y+b) for x, y in points]
    return points


def count(m, precision):
    if m < 3 or m % 2 == 0:
        raise ValueError('choose an odd length of at least three')
    scale = 1 << precision
    if scale <= 8*m:
        raise ValueError('choose a higher precision')
    grid = coefficient_grid(2*m, scale)
    # The grid's j-th point approximates scale*exp(ij(pi-pi/(2m)))/sin(pi/(2m)).
    # The powers 4j are the m-th roots, in reverse order.
    roots = []
    for j in range(m):
        exponent = (4*j) % (4*m)
        x, y = grid[exponent % (2*m)]
        roots.append((x, y) if exponent < 2*m else (-x, -y))
    a = -grid[1][0]
    b = grid[0][0]
    # cos(pi/(2m)) is the ratio of the two exact coordinates approximated by a,b.
    lower = 2*scale*(b-2) // (a+2) - 3*m
    upper = (2*scale*(b+2) + a-3) // (a-2) + 3*m
    left = subset_sums(roots[:m//2])
    cells = defaultdict(list)
    for x, y in subset_sums(roots[m//2:]):
        cells[x//scale, y//scale].append((x, y))
    inside = undecided = 0
    for a, b in left:
        for i in range((-a-upper)//scale, (-a+upper)//scale+1):
            for j in range((-b-upper)//scale, (-b+upper)//scale+1):
                for x, y in cells.get((i, j), ()):
                    r2 = (a+x)**2 + (b+y)**2
                    if r2 < lower**2:
                        inside += 1
                    elif r2 <= upper**2:
                        undecided += 1
    return inside, undecided


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='+', type=int)
    parser.add_argument('--precision', default=36, type=int)
    args = parser.parse_args()
    for m in args.orders:
        print(m, *count(m, args.precision), flush=True)
