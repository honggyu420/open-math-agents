"""Check the nine-bit Dyck bridge and optional full-graph realizations."""
import argparse
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("cluster", HERE / "forest-cluster-check.py")
cluster = module_from_spec(spec)
spec.loader.exec_module(cluster)
PATCH = set((HERE / "forest-bridge-nine.txt").read_text().split())
EXTERIORS = {"001001001", "010010010", "100100100",
             "110110110", "101101101", "011011011"}


@lru_cache(maxsize=None)
def initial(word):
    u = int(word, 2)
    size = len(word)
    val, plus = cluster.profile(u, size)
    _, minus = cluster.profile(cluster.reverse_complement(u, size), size)
    return val ^ (plus or minus)


def errors(colors):
    return sum(a == b for a, b in zip(colors, colors[1:] + colors[:1]))


def all_words(length):
    return map(''.join, product('01', repeat=length))


def check_table(interior):
    core = '1' + interior + '0'
    for z in all_words(9):
        circle = core + z
        m = len(circle)
        before, after = [], []
        for i in range(m):
            u = (circle * 2)[i:i + m - 2]
            k = (-i) % m  # apparent position of the distinguished core
            tag = u[:k] + '*' + u[k + len(core):] if k <= 7 else ''
            val = initial(u)
            before.append(val)
            after.append(val ^ (tag in PATCH))
        gain = errors(before) - errors(after)
        assert gain == 2 * (z in EXTERIORS), (interior, z, gain)
        if z in EXTERIORS:
            assert errors(before) == 3


def primitive_dyck(word):
    height = 0
    for i, bit in enumerate(word):
        height += 1 if bit == '1' else -1
        if i + 1 < len(word) and height <= 0:
            return False
    return height == 0


def check_order(n):
    m = n + 1
    p = m - 9
    assert p > m // 2
    size = n - 1
    old, new = [], []
    for u in all_words(size):
        val = initial(u)
        marks = [u[:i] + '*' + u[i+p:] for i in range(8) if primitive_dyck(u[i:i+p])]
        assert len(marks) <= 1
        old.append(val)
        new.append(val ^ any(tag in PATCH for tag in marks))
    mask = (1 << size) - 1
    repairs = {-3: 0, 3: 0}
    for orbit in cluster.rotations(m):
        e0, e1 = (errors([colors[w & mask] for w in orbit]) for colors in (old, new))
        w = format(orbit[0], f"0{m}b")
        tags = []
        for i in range(len(orbit)):
            rotation = (w * 2)[i:i+m]
            if primitive_dyck(rotation[:p]):
                tags.append(rotation[p:])
        assert len(tags) <= 1
        predicted = bool(tags and tags[0] in EXTERIORS)
        assert e0 - e1 == 2 * predicted
        if predicted:
            assert e0 == 3 and e1 == 1 and len(orbit) == m
            repairs[2*w.count('1')-m] += 1
    h = n // 2
    per_sign = 3 * comb(2*(h-5), h-5) // (h-4)
    assert repairs == {-3: per_sign, 3: per_sign}
    print(f"order {n}: {per_sign} additional sharp necklaces per sign", flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--orders', nargs='*', type=int, default=[])
    args = parser.parse_args()
    assert len(PATCH) == 42
    assert all(len(x) == 8 and x.count('*') == 1 and set(x) <= set('01*') for x in PATCH)
    for dyck in ('10', '1100'):
        check_table(dyck)
    print('verified 1,024 finite exterior cases', flush=True)
    for order in args.orders:
        check_order(order)
