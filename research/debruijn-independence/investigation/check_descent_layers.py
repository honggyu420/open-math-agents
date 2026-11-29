"""Construct the optimum for up to two or three linear descents and check all shifts."""
import argparse
import gzip
import math
from pathlib import Path


def choose(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0


def descents(word, n):
    return [i for i in range(1, n) if (word >> (n-i-1)) & 3 == 2]


def flipped(word, n, left, right, depth):
    gap = right - left
    if depth != 3 or gap % 2 == 0:
        return 0
    if 3*gap != n+1:
        return int(3*gap > n+1)
    ascent = next(i for i in range(left+1, right)
                  if (word >> (n-i-1)) & 3 == 1)
    return int(2*(ascent-left) > gap)


def three_mark_value(word, n, positions):
    m = n+1
    first, second, third = positions
    # The visible marks in order follow the gap that contains the omitted bit.
    g = m - (third - first)
    d = second - first
    e = third - second
    phase_at_start = int(g % 2 == 0) ^ flipped(word, n, first, second, 3)
    phase_at_next = int(d % 2 == 0) ^ flipped(word, n, second, third, 3)
    need_defect = phase_at_next ^ phase_at_start ^ (g % 2)
    # Omission is g-first steps after the preceding mark. The first two
    # omitted sites (the mark and the following bit) are lower-layer words.
    offset = g - first
    assert 2 <= offset < g
    early_defect = need_defect and phase_at_start == 1
    return phase_at_start ^ (offset % 2) ^ early_defect


def member(word, n, depth, simple):
    positions = descents(word, n)
    if not positions:
        leading_zeros = n - word.bit_length()
        return leading_zeros % 2 == (0 if simple else 1)
    if len(positions) > depth:
        return False
    if len(positions) == 1:
        return positions[0] % 2 == 0
    if len(positions) == 2:
        return int(positions[0] % 2 == 0) ^ flipped(word, n, *positions, depth)
    return three_mark_value(word, n, positions)


def check(n, depth, certificate=False):
    m = n+1
    if n < 2 or n % 2 or depth not in (2, 3):
        raise ValueError('requires even n >= 2 and depth 2 or 3')
    if certificate:
        if depth != 3:
            raise ValueError('the supplied certificates cover three descents')
        path = Path(__file__).resolve().parents[1] / 'certificates' / f'binary-{n}-three-descents.bits.gz'
        with gzip.open(path, 'rb') as handle:
            bitmap = handle.read()
        assert len(bitmap)*8 == 1 << n
    for simple in (False, True):
        if certificate:
            indicator = [(bitmap[w//8] >> (w%8)) & 1 for w in range(1 << n)]
            if not simple:
                for ones in range(n+1):
                    indicator[(1 << ones)-1] ^= 1
            assert all(len(descents(w, n)) <= depth for w, selected in enumerate(indicator) if selected)
        else:
            indicator = [member(w, n, depth, simple) for w in range(1 << n)]
        h = n // 2
        numerator = h * sum(choose(m, 2*k) for k in range(1, depth+1))
        numerator += (depth+1)*choose(m, 2*depth+2)
        # Repeated three-mark circles shorten the period. Some other
        # equilateral circles still use three defects in the construction.
        correction = loss = 0
        if depth == 3 and m % 3 == 0:
            colors = (m//3-1)//2
            correction = 2*colors
            loss = (colors**3-colors)//3
        quotient, remainder = divmod(6*numerator-m*correction, 6*m)
        assert remainder == 0 and sum(indicator) == quotient+simple-(0 if certificate else loss)
        for word, selected in enumerate(indicator):
            if selected:
                for last in (0, 1):
                    other = (2*word+last) % (1 << n)
                    assert (simple and word == other) or not indicator[other]
        print(f'n={n} descents<={depth} simple={simple} size={sum(indicator)} upper={quotient+simple}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='+', type=int)
    parser.add_argument('--depth', choices=(2, 3), type=int, required=True)
    parser.add_argument('--certificate', action='store_true', help='verify a supplied bitmap and its loop-retained partner')
    args = parser.parse_args()
    for order in args.orders:
        check(order, args.depth, args.certificate)
