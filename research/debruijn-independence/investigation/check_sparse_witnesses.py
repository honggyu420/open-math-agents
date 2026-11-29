"""Check full independent sets and all prescribed weight-three phases.

    python3 investigation/check_sparse_witnesses.py

This finite verifier uses only the Python standard library. Bit x%8 of byte
x//8 records the membership of the n-bit word encoded by the integer x.
"""
import argparse
from math import gcd
from pathlib import Path

from check_five_boundary import choose_position, cores
from sparse_placement import split_distance, symmetric_distance


def pin(mapping, key, value):
    if key in mapping and mapping[key] != value:
        raise ValueError(f'incompatible context colors at {key}')
    mapping[key] = value


def sparse_colors(n, rule):
    """Determine every context of weight at most three and every required split."""
    mask = (1 << (n - 1)) - 1
    colors = {0: 0}
    pins = {}
    for weight in (1, 2, 3):
        for core, length, gaps in cores(n, weight):
            a = n - length + 2
            left = core >> 1
            right = (core << (a - 2)) & mask
            required = (a - 1) % 2 ^ colors[left] ^ colors[right] ^ int(weight == 1)
            split = None
            if required:
                split = rule(a, *gaps) if weight == 3 else choose_position(n, weight, a, gaps)
                if not 1 <= split < a:
                    raise ValueError(f'split outside gap: {(a, *gaps)} at {split}')
            for t in range(1, a):
                x = core << (t - 1)
                u, v = x >> 1, x & mask
                equal = t == split
                pins[x] = equal
                pin(colors, v, colors[u] ^ int(u == 0) ^ 1 ^ int(equal))
    return colors, pins


def check(n, path, rule=split_distance, reverse_complement=False):
    if n < 6 or n % 2:
        raise ValueError('expected an even order n >= 6')
    raw = path.read_bytes()
    size = 1 << n
    if len(raw) != size // 8:
        raise ValueError(f'wrong bitmap size at order {n}')
    selected = {x for x in range(size) if (raw[x // 8] >> (x % 8)) & 1}
    if reverse_complement:
        for x in selected:
            reflected = (size - 1) ^ int(format(x, f'0{n}b')[::-1], 2)
            if reflected not in selected:
                raise ValueError(f'reverse complement of {x} is absent')
    # Check independence on the graph itself before using the cut model.
    for x in selected:
        for t in (0, 1):
            y = (2 * x + t) % size
            if x != y and y in selected:
                raise ValueError(f'adjacent selected words {x}, {y}')
    m = n + 1
    necklaces = sum(1 << gcd(m, j) for j in range(m)) // m
    upper = size // 2 + 1 - necklaces // 4
    if len(selected) != upper:
        raise ValueError(f'expected {upper} vertices, found {len(selected)}')

    colors, pins = sparse_colors(n, rule)
    mask = size // 2 - 1
    constants = {0, mask}
    pin(colors, mask, 0)
    for x in selected - {0, size - 1}:
        u, v = x >> 1, x & mask
        pin(colors, u, int(u in constants))
        pin(colors, v, 1)
    # Unused higher-weight contexts can take color zero. Checking every word
    # verifies that this choice realizes both the complete bitmap and the pins.
    for x in range(size):
        u, v = x >> 1, x & mask
        tail = colors.get(u, 0) ^ int(u in constants)
        head = colors.get(v, 0)
        selected_by_color = x in (0, size - 1) or tail < head
        if selected_by_color != (x in selected):
            raise ValueError(f'full cut mismatch at word {x}')
        if x in pins and (tail == head) != pins[x]:
            raise ValueError(f'incorrect prescribed equality at word {x}')
    return len(selected), sum(pins.values())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='*')
    parser.add_argument('--symmetric', action='store_true', help='check the reverse-complement seed and bitmaps')
    options = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / 'certificates'
    default_orders = [6, 8, 10, 12] if options.symmetric else [6, 8, 10, 12, 14, 16]
    label, rule = ('sparse-rc', symmetric_distance) if options.symmetric else ('sparse16', split_distance)
    for order in options.orders or default_orders:
        count, equalities = check(order, root / f'binary-{order}-{label}.bits', rule,
                                  reverse_complement=options.symmetric)
        print(f'n={order}: {count} independent words, {equalities} prescribed equality labels')
