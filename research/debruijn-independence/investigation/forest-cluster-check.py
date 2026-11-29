"""Verify the odd-cluster selection formula directly on binary necklaces."""

import argparse
from collections import Counter
from math import comb


def rotations(length):
    seen = set()
    mask = (1 << length) - 1
    for start in range(1 << length):
        if start in seen:
            continue
        orbit = []
        w = start
        while w not in seen:
            seen.add(w)
            orbit.append(w)
            w = (w << 1 & mask) | (w >> (length - 1))
        yield orbit


def reverse_complement(w, length):
    return int(format(w ^ ((1 << length) - 1), f"0{length}b")[::-1], 2)


def positive_flip(bits, unmatched):
    if not unmatched:
        return False
    length = len(bits)
    for j, i in enumerate(unmatched):
        next_mark = unmatched[j + 1] if j + 1 < len(unmatched) else length
        if next_mark > i + 1:
            break
    else:
        return False
    if j + 1 < len(unmatched):
        return j % 2 == 0
    block = bits[len(unmatched):]
    wrapped = 0
    while len(block) > 2:
        height = 0
        for symbol in block[:-1]:
            height += 1 if symbol == '1' else -1
            if height == 0:
                break
        if height == 0:
            break
        wrapped += 1
        block = block[1:-1]
    return wrapped % 2 == 0


def profile(w, length):
    bits = format(w, f"0{length}b")
    lower = height = 0
    strict = True
    unmatched = []
    for i, b in enumerate(bits):
        height += 1 if b == '1' else -1
        lower = min(lower, height)
        strict &= height > 0
        if b == '1':
            unmatched.append(i)
        elif unmatched:
            unmatched.pop()
    return lower % 2, strict and positive_flip(bits, unmatched)


def mark_at_start(w, length):
    height = 0
    for bit in format(w, f"0{length}b"):
        height += 1 if bit == '1' else -1
        if height <= 0:
            return False
    return True


def catalan_power(a, degree):
    if a == 0:
        return int(degree == 0)
    return a * comb(2 * degree + a, degree) // (2 * degree + a)


def verify(n):
    m, length = n + 1, n - 1
    mask = (1 << length) - 1
    color, chosen = zip(*(profile(u, length) for u in range(1 << length)))
    new = [
        c ^ (chosen[u] or chosen[reverse_complement(u, length)])
        for u, c in enumerate(color)
    ]
    sharp = total = 0
    primitive_sharp = Counter()
    for orbit in rotations(m):
        total += 1
        rise = 2 * bin(orbit[0]).count('1') - m
        contexts = [new[w & mask] for w in orbit]
        errors = sum(a == b for a, b in zip(contexts, contexts[1:] + contexts[:1]))
        if len(orbit) == 1:
            assert errors == 1
            sharp += 1
            continue
        starts = [
            mark_at_start(w if rise > 0 else reverse_complement(w, m), m) for w in orbit
        ]
        pivot = starts.index(False)
        arranged = ''.join('1' if b else '0' for b in starts[pivot:] + starts[:pivot])
        odd_clusters = sum(len(run) % 2 for run in arranged.split('0'))
        assert errors == odd_clusters, (n, orbit[0], errors, odd_clusters)
        sharp += errors == 1
        if errors == 1 and len(orbit) == m:
            primitive_sharp[rise] += 1
    cut_size = sum(
        new[w >> 1] == 0 and new[w & mask] == 1 for w in range(1 << n)
    )
    assert 2 * cut_size == (1 << n) - 1 - sum(comb(2*j, j) for j in range(n // 2))
    for r in range(1, m, 2):
        k, degree = (r - 1) // 2, (m - r) // 2
        predicted = catalan_power(k + 1, degree) - catalan_power(k, degree)
        assert primitive_sharp[r] == primitive_sharp[-r] == predicted
    expected_sharp = 2
    for d in range(3, m + 1, 2):
        if m % d == 0:
            j = (d - 1) // 2
            expected_sharp += 2 * (catalan_power(1, j + 1) - catalan_power(1, j))
    assert sharp == expected_sharp
    return sharp, total, cut_size


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("max_order", nargs="?", type=int, default=16)
    args = parser.parse_args()
    for order in range(6, args.max_order + 1, 2):
        count, total, size = verify(order)
        print(f"order {order}: sharp on {count}/{total} necklaces, cut size {size}", flush=True)
