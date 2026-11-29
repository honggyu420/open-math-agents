"""Construct a complement-disjoint maximum and check every orbit and shift."""

import argparse
import sys
from math import comb, gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from debruijn_odd import sine_weights


def check(n):
    if n < 2 or n % 2:
        raise ValueError("order must be a positive even integer")
    weights, tolerance = sine_weights(n, 2)
    scores = [0]
    for coefficient in weights:
        scores = [value for score in scores
                  for value in (score - coefficient, score + coefficient)]
    signs = [(s > tolerance) - (s < -tolerance) for s in scores]
    mask = (1 << (n - 1)) - 1
    full = 2 * mask + 1
    colors = bytearray(sign > 0 or (sign == 0 and (u & 1))
                       for u, sign in enumerate(signs))

    def successor(w):
        return ((w & mask) << 1) | (1 - (w >> (n - 1)))

    def orbits():
        seen = bytearray(full + 1)
        for start in range(full + 1):
            if seen[start]:
                continue
            orbit = []
            word = start
            while not seen[word]:
                seen[word] = 1
                orbit.append(word)
                word = successor(word)
            assert word == start
            yield orbit

    for orbit in orbits():
        word = orbit[0]
        if signs[word >> 1] or signs[word & mask]:
            continue
        half = len(orbit) // 2
        for k, word in enumerate(orbit):
            assert signs[word & mask] == 0
            colors[word & mask] = (k % 2) ^ (k >= half)
    assert all(colors[u] != colors[mask ^ u] for u in range(mask + 1))
    selected = bytearray(colors[w >> 1] == 0 and colors[w & mask] == 1
                         for w in range(full + 1))
    counts = {}
    for orbit in orbits():
        assert 2 * sum(selected[w] for w in orbit) == len(orbit) - 2
        w = orbit[0]
        changes = bin(w ^ successor(w)).count("1")
        counts[changes] = counts.get(changes, 0) + 1
    for w, chosen in enumerate(selected):
        if chosen:
            successor0 = (w & mask) << 1
            assert not (selected[w ^ full] or selected[successor0]
                        or selected[successor0 + 1])
    for r in range(1, n, 2):
        expected = 0
        for shift in range(n):
            d = gcd(n, shift)
            repeats = n // d
            if r % repeats == 0:
                expected += comb(d, r // repeats)
        assert n * counts[r] == expected
    return sum(selected), sum(counts.values())


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("orders", nargs="+", type=int)
    for n in args.parse_args().orders:
        size, count = check(n)
        print(f"n={n}  complement-disjoint optimum={size}  orbits={count}")
