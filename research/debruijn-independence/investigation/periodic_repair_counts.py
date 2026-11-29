"""Evaluate the periodic descent repair lower bounds over the proper periods."""
import argparse
from itertools import product
from math import gcd, prod


def bounds(m):
    deficit = boundary = incidences = 0
    for p in range(3, m, 2):
        if m % p:
            continue
        q = m // p
        for bits in product((0, 1), repeat=p):
            if any(bits[i] and bits[(i + 1) % p] for i in range(p)):
                continue
            rotation = {bits[i:] + bits[:i] for i in range(p)}
            if len(rotation) != p or bits != min(rotation):
                continue
            marks = [i for i, value in enumerate(bits) if value]
            gaps = [b - a for a, b in zip(marks, marks[1:] + [marks[0] + p])]
            alphabet = prod(g - 1 for g in gaps)
            necklaces = sum(alphabet ** gcd(q, i) for i in range(q)) // q
            difference = alphabet ** q - necklaces
            potential = sum(min(2, g - 2) for g in gaps)
            extra = max(min(2, max(0, g - 4)) for g in gaps)
            b = max(p // 3, 2 * len(marks), p - potential - extra)
            assert difference % 4 == 0
            deficit += difference // 4
            boundary += b * difference // 2
            incidences += p * difference // 2
    return deficit, boundary, incidences


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m', nargs='*', type=int, default=[9, 15, 33])
    for m in parser.parse_args().m:
        if m < 3 or m % 2 == 0:
            raise ValueError('m must be odd and at least 3')
        print(m, *bounds(m))
