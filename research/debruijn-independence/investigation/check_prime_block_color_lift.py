"""Check the prime block-color lift on all small words and a certified larger order."""
from itertools import product
from pathlib import Path
from random import Random
import sys

from check_primitive_decoration_obstruction import period
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from debruijn_odd import sine_weights


def index(bits):
    result = 0
    for bit in bits:
        result = 2*result + bit
    return result


def binary_colors(q):
    if q == 17:
        data = (Path(__file__).resolve().parents[1] / 'certificates' / 'looped-16.bits').read_bytes()
        result = [0]*2**15
        for w in range(2**16):
            if data[w//8] >> (w%8) & 1:
                result[w % 2**15] = 1
        return result
    necklaces = list(product((0,1), repeat=q))
    for table in product((0,1), repeat=2**(q-2)):
        for x in necklaces:
            d = [table[index((x+x)[j+1:j+q-1])] for j in range(q)]
            if sum(d[j] == d[(j+1)%q] for j in range(q)) != q // period(x):
                break
        else:
            return table
    raise ValueError('no sharp smaller coloring')


def check(q, p=3):
    d = binary_colors(q)
    weights, tol = sine_weights(q, 2**(p-1))
    alpha = 2**p
    def color(seq, j):
        others = (seq+seq)[j+1:j+q]
        score = sum((a//2)*w for a, w in zip(others, weights))
        if abs(score) > tol:
            return int(score > 0)
        return d[index(a%2 for a in others[:-1])]
    def check_seq(seq):
        cs = [color(seq, j) for j in range(q)]
        assert sum(c == cs[(j+1)%q] for j,c in enumerate(cs)) == q//period(seq)
        for j in range(q):
            modified = list(seq)
            modified[j] ^= alpha-1
            modified[(j-1)%q] ^= 1
            assert color(tuple(modified),j) == cs[j]
    if q <= 5:
        num = 0
        for seq in product(range(alpha),repeat=q):
            check_seq(seq)
            num += 1
    else:
        rng = Random(q)
        num = 0
        for _ in range(1024):
            beta = [rng.randrange(2) for _ in range(q)]
            prefix = rng.randrange(alpha//2)
            for seq in (tuple(rng.randrange(alpha) for _ in range(q)),
                        tuple(2*prefix+b for b in beta)):
                check_seq(seq)
                num += 1
    print(f'p={p}, q={q}: checked {num} complete block circles and every omitted boundary bit.')


if __name__ == '__main__':
    for q in (3,5,17):
        check(q)
