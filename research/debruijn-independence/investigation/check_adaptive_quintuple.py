"""Replay an all-circumference quintuple witness without its 2-SAT encoder."""

from collections import Counter
from functools import cache
import gzip
from itertools import product
from pathlib import Path


def rooted_shapes(size):
    scale = 15 * size
    for bins in product(range(15), repeat=size-1):
        marks = (0, *sorted(size*b + i + 1 for i, b in enumerate(bins)))
        yield scale, marks


def rotate(gaps, pos):
    return gaps[pos:] + gaps[:pos]


def canonical(gaps):
    return min(rotate(gaps, j) for j in range(len(gaps)))


def as_gaps(scale, sites):
    return tuple((q-p) % scale for p, q in zip(sites, sites[1:] + sites[:1]))


def read_ranks():
    words = sorted({canonical(as_gaps(m, xs)) for m, xs in rooted_shapes(5)})
    raw = gzip.decompress(Path(__file__).with_name("adaptive-quintuple-ranks.bin.gz").read_bytes())
    assert len(words) == len(raw) == 10125 and max(raw) < 5
    return dict(zip(words, raw))


@cache
def winner75(g):
    root = canonical(g)
    j = next(i for i in range(5) if rotate(g, i) == root)
    return (j + RANKS[root]) % 5


def chamber(scale, sites):
    start = sites[0]
    bins = [divmod(15*(x-start), scale) for x in sites[1:]]
    rem = sorted(r for _, r in bins)
    assert rem[0] != 0 and len(set(rem)) == 4
    xs = (0, *(5*b + 1 + rem.index(r) for b, r in bins))
    return as_gaps(75, xs)


def choose(scale, sites):
    return winner75(chamber(scale, sites))


def check():
    rank_counts = Counter()
    free = 0
    for m, xs in rooted_shapes(5):
        g = as_gaps(m, xs)
        t = choose(m, xs)
        val = [5*x-i*m for i, x in enumerate(xs)]
        rank_counts[sorted(range(5), key=val.__getitem__).index(t)] += 1
        if 3*max(g) < m:
            assert t == val.index(min(val))
            free += 1
        for j in range(5):
            if not (t-j) % 5 % 2:
                continue
            lower = [i for i in range(5) if i not in ((j-1) % 5, j)]
            scores = [3*xs[i] - n*m for n, i in enumerate(lower)]
            u = scores.index(min(scores))
            assert (u - lower.index((j+1) % 5)) % 3 % 2 == 0
    assert free == 6875
    for m, six in rooted_shapes(6):
        left = six[:2] + six[3:]
        right = six[:1] + six[2:]
        a, b = choose(m, left), choose(m, right)
        assert not ((a-1) % 5 % 2 and (b-2) % 5 % 2)
        assert not ((b-1) % 5 % 2 and (a-2) % 5 % 2)
    print("Five chambers", sum(rank_counts.values()), "free", free)
    print("Six chambers", 15**5, "affine rank counts", sorted(rank_counts.items()))


RANKS = read_ranks()

if __name__ == "__main__":
    check()
