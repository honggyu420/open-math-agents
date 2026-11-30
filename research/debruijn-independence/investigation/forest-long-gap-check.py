"""Exhaustively check the two-gap theorem over all cutoffs."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import argparse

spec = spec_from_file_location('cluster', Path(__file__).with_name('forest-cluster-check.py'))
cluster = module_from_spec(spec)
spec.loader.exec_module(cluster)


def prefix_data(bits):
    height = 0
    stack = []
    for i, bit in enumerate(bits):
        if bit == '1':
            stack.append(i)
            height += 1
        else:
            height -= 1
            if stack:
                stack.pop()
        if height <= 0:
            return None
    return [b-a-1 for a, b in zip(stack, stack[1:] + [len(bits)])]


def plus_flip(bits, cutoff):
    for skip in range(cutoff+1):
        gaps = prefix_data(bits[skip:])
        if gaps is not None:
            return next((i % 2 == 0 for i, g in enumerate(gaps) if g > cutoff), False)
    return False


def verify(n):
    m, size = n+1, n-1
    words = [format(u, f'0{size}b') for u in range(1 << size)]
    raw = [cluster.profile(u, size)[0] for u in range(1 << size)]
    orbits = list(cluster.rotations(m))
    checked = 0
    for cutoff in range(0, m-2, 2):
        flags = [plus_flip(w, cutoff) for w in words]
        colors = [c ^ (flags[u] or flags[cluster.reverse_complement(u, size)])
                  for u, c in enumerate(raw)]
        for orbit in orbits:
            if len(orbit) == 1:
                continue
            rise = 2*bin(orbit[0]).count("1")-m
            marks = [i for i, w in enumerate(orbit)
                     if cluster.mark_at_start(w if rise > 0 else cluster.reverse_complement(w, m), m)]
            d = len(orbit)
            gaps = [b-a-1 for a, b in zip(marks, marks[1:]+[marks[0]+d])]
            long = [i for i, g in enumerate(gaps) if g > cutoff]
            if len(long) * (m//d) < 2:
                continue
            groups = [b-a for a, b in zip(long, long[1:]+[long[0]+len(marks)])]
            parity = sum(q % 2 for q in groups)
            local = [colors[w & ((1 << size)-1)] for w in orbit]
            assert sum(a == b for a, b in zip(local, local[1:] + local[:1])) == parity
            checked += 1
    return checked


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('max_order', nargs='?', type=int, default=14)
    for order in range(6, parser.parse_args().max_order+1, 2):
        print(f'order {order}: {verify(order)} qualifying cutoff-necklace pairs', flush=True)
