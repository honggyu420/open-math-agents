"""Construct and check the sharp binary de Bruijn sets on words of weight <= 4.

Only the Python standard library is needed. Word integers use their most
significant bit as their first letter. The n-word zero is the sole difference
between the two returned sets. The construction below applies at even n >= 6.

    python3 check_five_boundary.py 6 8 14 30 36
"""

import argparse
from itertools import combinations
from math import comb


def split_three(a, b, c, cover_triples=False):
    """Split the demanded distance a of an oriented three-one necklace."""
    if a % 2 == 0:
        if b % 2 == 0:
            q = a - 1 if b < c < a else a - 2
        elif b == 1:
            q = 2 if cover_triples or a <= c else 1
        elif b > a:
            q = a - (b + c) // 2
        else:
            q = 2
    elif cover_triples and c == 1 and a > b > 1 and b % 2:
        q = max(3, a - 4)
    elif c == 1:
        q = a - 2
    elif cover_triples and a == b and 1 < c < a and c % 2:
        q = a - c + 1
    elif a == b:
        q = a - c - 1
    elif a < b:
        q = a - c + 1
    else:
        q = b + 1
    return max(1, min(a - 1, q))


def cores(n, k):
    """Give each possible trimmed word, its length and successive one distances."""
    if k == 1:
        yield 1, 1, ()
        return
    for length in range(k, n + 1):
        for middle in combinations(range(1, length - 1), k - 2):
            positions = (0,) + middle + (length - 1,)
            word = sum(1 << (length - 1 - j) for j in positions)
            gaps = tuple(b - a for a, b in zip(positions, positions[1:]))
            yield word, length, gaps


def choose_position(n, weight, a, gaps, cover_triples=False):
    if weight == 1:
        return n - 1
    if weight == 2:
        half = a // 2
        return half + int(half % 2 == 1 and half > gaps[0])
    if weight == 3:
        return split_three(a, *gaps, cover_triples=cover_triples)
    # The upper necklaces here have weight five. The induced graph does not
    # constrain them, so each required fourth-layer run may split at its start.
    return 1


def construct(n, cover_triples=False):
    if n < 6 or n % 2:
        raise ValueError("choose an even order n >= 6")
    context_mask = (1 << (n - 1)) - 1
    colors = {0: 0}
    selected = {0}
    for weight in range(1, 5):
        word_count = 0
        for core, length, gaps in cores(n, weight):
            # Across this path the core shifts one place left at each edge,
            # from a maximal leading zero run to a maximal trailing zero run.
            a = n - length + 2
            left = core >> 1
            right = (core << (a - 2)) & context_mask
            start, end = colors[left], colors[right]
            split_at_zero = int(weight == 1)
            required = ((a - 1) % 2) ^ start ^ end ^ split_at_zero
            chosen = choose_position(n, weight, a, gaps, cover_triples) if required else None
            assert chosen is None or 1 <= chosen < a
            current = start
            for q in range(1, a):
                x = core << (q - 1)
                u, v = x >> 1, x & context_mask
                outgoing = current ^ int(u == 0)
                incoming = 1 ^ outgoing ^ int(q == chosen)
                if v in colors:
                    assert colors[v] == incoming
                colors[v] = incoming
                if outgoing == 0 and incoming == 1:
                    selected.add(x)
                current = incoming
                word_count += 1
            assert current == end
        assert word_count == comb(n, weight)
    assert len(colors) == sum(comb(n - 1, j) for j in range(5))
    return selected, selected - {0}


def shifts_are_independent(n, selected, retain_loops):
    mask = (1 << n) - 1
    for word in selected:
        for bit in (0, 1):
            neighbor = ((word << 1) & mask) | bit
            if neighbor in selected and (retain_loops or neighbor != word):
                return False
    return True


def check(n, cover_triples=False):
    simple, looped = construct(n, cover_triples)
    assert all(bin(x).count("1") <= 4 for x in simple)
    assert shifts_are_independent(n, simple, False)
    assert shifts_are_independent(n, looped, True)
    m = n + 1
    # Each weight-two and weight-four length-m necklace has period m (m is
    # odd). Their n-windows partition exactly the Hamming layers 1 through 4.
    upper = sum((comb(m, k) // m) * ((m - 1) // 2) for k in (2, 4))
    assert upper == n * n * (n * n - 3 * n + 14) // 48
    assert len(looped) == upper
    assert len(simple) == upper + 1
    if cover_triples:
        for gap in range(3, n-4, 2):
            u = (3 << (gap-1)) | 1
            its_reverse = int(format(u, f"0{n}b")[::-1], 2)
            assert u in simple and its_reverse in simple
        if n in (10, 12):
            from pathlib import Path
            certificate = Path(__file__).resolve().parents[1] / f"certificates/binary-{n}-projection.bits"
            data = certificate.read_bytes()
            assert len(data) == 1 << (n-3)
            full = {x for x in range(1 << n) if (data[x//8] >> (x%8)) & 1}
            assert len(full) == {10: 466, 12: 1891}[n]
            assert shifts_are_independent(n, full, False)
            assert {x for x in full if bin(x).count("1") <= 3} == {
                x for x in simple if bin(x).count("1") <= 3}
    return len(simple), len(looped)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="+")
    parser.add_argument("--cover-triples", action="store_true", help="use the split rule compatible with the projected triples")
    options = parser.parse_args()
    for order in options.orders:
        simple_count, looped_count = check(order, options.cover_triples)
        print(f"n={order} simple={simple_count} loop-retained={looped_count}", flush=True)
