"""Enumerate two synchronized block families and check their common sharp extension."""
import argparse
from itertools import product
from math import comb

from check_primitive_decoration_obstruction import mask, period, rotate
from check_repeated_fibers import block_colors


def check(p, q):
    m = p*q
    alpha = 2**(p-1)
    blocks = [format(2*v+1, f'0{p}b') for v in range(alpha)]
    target = ('0'*(p-1)+'1')*q
    seen_words = {}
    chosen = set()
    near_count = column_count = array_count = necklace_count = 0
    for letters in product(range(alpha), repeat=q):
        if letters != min(rotate(letters, j) for j in range(q)):
            continue
        e = period(letters)
        circle = ''.join(blocks[j] for j in letters)
        near = sum(a != b for a, b in zip(mask(circle), target)) <= q-3
        column = all(circle[h::p].count('0') >= 3 for h in range(p-1))
        near_count += e*near
        column_count += e*column
        if not (near or column):
            continue
        assert period(circle) == p*e
        necklace_count += 1
        array_count += e
        colors = block_colors(letters, alpha)
        values = [colors[i//p] ^ (i%p%2) for i in range(p*e)]
        for j in range(e):
            if colors[j] == colors[(j+1)%e] == 1:
                values[(j+1)*p-1] = 0
        assert sum(values) == (p*e-1)//2
        for i, value in enumerate(values):
            word = int(rotate(circle, i)[1:], 2)
            assert seen_words.setdefault(word, value) == value
            if value:
                chosen.add(word)
    wordmask = 2**(m-1)-1
    assert 0 not in chosen and wordmask not in chosen
    for word in chosen:
        first = (2*word) & wordmask
        assert first not in chosen and first+1 not in chosen
    assert column_count == (2**q - 1-q-comb(q,2))**(p-1)
    lower = sum(comb(q,h)*(p-2)**h*(p-1)**(q-h) for h in range((q-3)//2+1))
    assert near_count >= lower
    print(f'p={p}, q={q}: {near_count} near-mask and {column_count} column arrays, '
          f'{array_count} in union, {necklace_count} sharp necklaces, '
          f'{len(chosen)} selected out of {len(seen_words)} touched windows.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--large', action='store_true', help='include the 4**9 aligned arrays')
    args = parser.parse_args()
    for p, q in [(3, 3), (5, 3), (3, 5), (3, 7)] + ([(3, 9)] if args.large else []):
        check(p, q)
