"""Build the modified cuts and verify both successors in the actual de Bruijn graph."""

import argparse
from low_amplitude import coefficient_grid, count, signed_sums


def check(n):
    bits = 36
    scale = 1 << bits
    coefficients = coefficient_grid(n, scale)
    contexts = signed_sums(coefficients[1:])
    # signed_sums assigns the least significant bit to the first coefficient.
    colors = bytearray(y > 0 for _, y in contexts)
    parity = {}
    for context, (x, y) in enumerate(contexts):
        for bit in (0, 1):
            a = (2 * bit - 1) * coefficients[0][0]
            r2 = (x+a)**2 + y*y
            if r2 < (2*scale - 3*n)**2:
                assert context not in parity
                parity[context] = (bit + bin(context).count('1')) % 2
            else:
                assert r2 > (2*scale + 3*n)**2
    words = 1 << n
    selected = bytearray(words)
    counts = []
    for orientation in (0, 1):
        for context, p in parity.items():
            colors[context] = p ^ orientation
        for w in range(words):
            selected[w] = colors[w % (words//2)] == 0 and colors[w >> 1] == 1
        for w, member in enumerate(selected):
            if member:
                assert not selected[w >> 1]
                assert not selected[(w >> 1) | (words >> 1)]
        counts.append(sum(selected))
    inside, undecided = count(n, bits)
    assert undecided == 0 and len(parity) == inside
    bound = ((n-1)*words + inside)//(2*n)
    assert counts == [bound, bound]
    print(f'n={n} constructed={counts} calculated={bound}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='+', type=int)
    for n in parser.parse_args().orders:
        check(n)
