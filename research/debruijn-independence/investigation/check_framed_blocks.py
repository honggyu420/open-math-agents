"""Verify the exact block family by enumerating windows and both shift edges."""
from itertools import product
from math import gcd
from check_repeated_fibers import block_colors


def check(blocks, q):
    p = len(blocks[0])
    n = p*q - 1
    windows = {}
    for labels in product(range(len(blocks)), repeat=q):
        circle = ''.join(blocks[i] for i in labels)
        colors = block_colors(labels, len(blocks))
        for i in range(n+1):
            j, t = divmod(i, p)
            w = circle[i+1:] + circle[:i]
            bit = (colors[j] ^ (t%2)) and not (t==p-1 and colors[(j+1)%q])
            assert windows.setdefault(w, bit) == bit
    chosen = {w for w in windows if windows[w]}
    for w in chosen:
        assert all(w[1:]+b not in chosen for b in '01')
    necklaces = sum(len(blocks)**gcd(i, q) for i in range(q)) // q
    assert len(windows) == p * len(blocks)**q
    assert 2 * len(chosen) == len(windows) - necklaces
    return len(windows), len(chosen)


if __name__ == '__main__':
    # One 00 delimiter per block. The two equal-weight blocks differ at adjacent sites.
    blocks = ['0011011', '0011101']
    print(check(blocks, 5))
    print(check(blocks, 7))
