"""Check the three-surplus repair on every word and odd circle."""

import argparse
from math import comb


def rotate(word, length):
    return ((word << 1) & ((1 << length) - 1)) | (word >> (length - 1))


def orbits(length):
    seen = set()
    for start in range(1 << length):
        if start in seen:
            continue
        orbit = []
        word = start
        while word not in seen:
            seen.add(word)
            orbit.append(word)
            word = rotate(word, length)
        yield orbit


def profile(word, length):
    height = lower = 0
    strict = True
    second_mark_adjacent = True
    for i in range(length - 1, -1, -1):
        height += 2 * ((word >> i) & 1) - 1
        lower = min(lower, height)
        strict &= height > 0
        if i < length - 1 and height < 2:
            second_mark_adjacent = False
    return lower % 2, strict and height == 1, strict and height == 3 and not second_mark_adjacent


def reverse_complement(word, length):
    return int(format(word ^ ((1 << length) - 1), f"0{length}b")[::-1], 2)


def catalan(j):
    return comb(2 * j, j) // (j + 1)


def check(n):
    m, length = n + 1, n - 1
    mask = (1 << length) - 1
    old, pair_heads, free = zip(*(profile(word, length) for word in range(1 << length)))
    positive = {u for u in range(1 << length) if free[u] or pair_heads[u]}
    flipped = positive | {reverse_complement(u, length) for u in positive}
    h = n // 2
    target = catalan(h) - catalan(h - 1)
    assert len(flipped) == 2 * target
    new = [c ^ (u in flipped) for u, c in enumerate(old)]

    def arc(w, colors):
        return colors[w >> 1] == 0 and colors[w & mask] == 1

    gains = [sum(arc(w, colors) for w in range(1 << n)) for colors in (old, new)]
    assert gains[1] - gains[0] == 2 * catalan(h) - 3 * catalan(h - 1)
    repaired = {-3: 0, 3: 0}
    for orbit in orbits(m):
        d = len(orbit)
        rise = 2 * bin(orbit[0]).count("1") - m
        imbalance = abs(rise) // (m // d)
        before, after = (sum(arc(w >> 1, colors) for w in orbit) for colors in (old, new))
        assert 2 * before + imbalance == d
        assert before <= after <= d // 2
        if rise in repaired and d == m:
            starts = []
            for word in orbit:
                if rise < 0:
                    word = reverse_complement(word, m)
                path = format(word, f"0{m}b")
                height = 0
                for symbol in path:
                    height += 1 if symbol == '1' else -1
                    if height <= 0:
                        break
                starts.append(height > 0)
            adjacent = any(a and b for a, b in zip(starts, starts[1:] + starts[:1]))
            assert (after == d // 2) == adjacent
            repaired[rise] += adjacent
    assert repaired == {-3: target, 3: target}
    return target, gains


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("max_order", nargs="?", type=int, default=14)
    args = parser.parse_args()
    for order in range(6, args.max_order + 1, 2):
        count, sizes = check(order)
        print(f"order {order}: {count} repaired per sign, cut {sizes[0]} -> {sizes[1]}")
