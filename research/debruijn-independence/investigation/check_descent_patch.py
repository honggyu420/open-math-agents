"""Verify every changed word and its neighbors against a certified descent bitmap.

Bits are written in reading order, so the leftmost symbol is the first symbol of
the word. Use verify_descent_certificate.cpp for the global starting bound.
"""
import argparse
import gzip
from pathlib import Path


def verify(n, bitmap_path, patch_path, base_size=None, loops=False, circles=False):
    fib = [1, 2]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    with gzip.open(bitmap_path, 'rb') as f:
        bitmap = f.read()
    assert len(bitmap) == (fib[n-1]+7)//8
    def seed(word):
        rank = sum(fib[j] for j in range(n-1) if word[j:j+2] == '10')
        if not rank:
            return word.count('1') % 2 == int(loops)
        return bool(bitmap[rank//8] & (1 << (rank%8)))

    with gzip.open(patch_path, 'rt', encoding='ascii') as f:
        words = [line.strip() for line in f]
    assert all(len(w) == n and set(w) <= {'0','1'} for w in words)
    flips = set(words)
    assert len(flips) == len(words)
    added = {w for w in flips if not seed(w)}
    for x in added:
        for bit in '01':
            for y in (x[1:]+bit, bit+x[:-1]):
                if loops or x != y:
                    assert not (seed(y) ^ (y in flips)), (x, y)
    if circles:
        touched = set()
        for word in flips:
            for last in '01':
                circle = word + last
                touched.add(min(circle[i:] + circle[:i] for i in range(n+1)))
        improved = regressions = 0
        for w in touched:
            windows = { (w+w)[i:i+n] for i in range(n+1) }
            capacity = int(not loops) if len(windows) == 1 else len(windows)//2
            before = sum(seed(v) for v in windows)
            after = sum(seed(v) ^ (v in flips) for v in windows)
            assert after <= capacity
            regressions += before == capacity and after != capacity
            improved += before < capacity and after == capacity
        print(f'{len(touched)} affected circles, {improved} newly sharp, '
              f'{regressions} previously sharp circles lost sharpness')
    removed = len(flips)-len(added)
    gain = len(added)-removed
    print(f'order {n}: {len(added)} added, {removed} removed, net {gain}')
    if base_size is not None:
        print(f'new independent set size {base_size+gain:,}')
    return gain


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('order', type=int)
    parser.add_argument('bitmap', type=Path)
    parser.add_argument('patch', type=Path)
    parser.add_argument('--base-size', type=int)
    parser.add_argument('--loops', action='store_true', help='verify against the loop-retained starting set')
    parser.add_argument('--circle-check', action='store_true', help='compare every affected necklace with the seed')
    a = parser.parse_args()
    verify(a.order, a.bitmap, a.patch, a.base_size, a.loops, a.circle_check)
