"""Exhaustively check the tilted ballot theorems through a supplied even order."""

import argparse
from fractions import Fraction
from itertools import product
from math import comb, gcd


def rotations(word):
    return tuple(dict.fromkeys(word[i:] + word[:i] for i in range(len(word))))


def words(length):
    return product((0, 1), repeat=length)


def necklaces(length):
    seen = set()
    for word in words(length):
        if word not in seen:
            orbit = rotations(word)
            seen.update(orbit)
            yield orbit


def status(word, a, b):
    heights = [0]
    for bit in word:
        heights.append(heights[-1] + (b if bit else -a))
    lower = min(heights)
    first_gap = min(heights[1:]) - heights[0]
    last_gap = min(heights[:-1]) - heights[-1]
    removed = any(gap > 0 and gap % 2 for gap in (first_gap, last_gap))
    return lower % 2, removed


def three_blocks(m, weight, a, b):
    direction = 1 if (a + b) * weight > a * m else -1
    for i in range(1, m - 1, 2):
        for j in range(i, (m - i) // 2 + 1, 2):
            k = m - i - j
            for u in range(i + 1):
                for v in range(j + 1):
                    w = weight - u - v
                    if 0 <= w <= k and all(
                        direction * ((a + b) * s - a * d) > 0
                        for d, s in ((i, u), (j, v), (k, w))
                    ):
                        return True
    return False


def signed_count_series(n, a, b):
    # If F=exp(sum c_j z^j/j), then k [z^k]F=sum_j c_j [z^(k-j)]F.
    c = [0]
    for j in range(1, n + 1):
        positive = sum(
            comb(j, k) for k in range(j + 1) if (a + b) * k >= a * j
        )
        c.append(2 * positive - 2**j if j % 2 else 2**j)
    coeffs = [1]
    for k in range(1, n + 1):
        value = sum(c[j] * coeffs[k - j] for j in range(1, k + 1))
        assert value % k == 0
        coeffs.append(value // k)
    return coeffs[n]


def verify(n, a, b, rotations_n, rotations_m):
    m = n + 1
    state = {x: status(x, a, b) for x in words(n)}
    size = sum(bit for bit, _ in state.values())
    removed = sum(drop for _, drop in state.values())
    assert removed == signed_count_series(n, a, b) == 2**n - 2 * size
    j = n // 2 if n // 2 % 2 else n // 2 - 1
    balanced = (2**n - comb(n, n // 2)) // 2
    assert size <= balanced
    assert (size == balanced) == (abs(Fraction(a, a + b) - Fraction(1, 2)) < Fraction(1, 2 * j))
    for x, (selected, deleted) in state.items():
        assert not (selected and deleted)
        for z in ((0,), (1,)):
            other, excluded = state[x[1:] + z]
            assert not (selected and other)
            assert deleted or excluded or selected != other
    for orbit in rotations_n:
        marks = [i for i, x in enumerate(orbit) if state[x][1]]
        if marks:
            assert all(
                (stop - start) % 2
                for start, stop in zip(marks, marks[1:] + [len(orbit) + marks[0]])
            )
        else:
            assert len(orbit) % 2 == 0
    failed = set()
    for orbit in rotations_m:
        d = len(orbit)
        score = sum(state[w[:-1]][0] for w in orbit)
        if score != d // 2:
            failed.add(sum(orbit[0]))
        primitive = orbit[0][:d]
        increments = [b if bit else -a for bit in primitive]
        if sum(increments) < 0:
            increments = [-v for v in reversed(increments)]
        heights = [0]
        for delta in increments * 2:
            heights.append(heights[-1] + delta)
        floors = [min(heights[i:i + d]) for i in range(d + 1)]
        errors = sum((right - left) % 2 for left, right in zip(floors, floors[1:]))
        assert 2 * score + errors == d
    for k in range(1, m):
        witness = three_blocks(m, k, a, b)
        assert k not in failed or witness
        if gcd(k, m) == 1:
            assert (k in failed) == witness


def representative_tilts(n):
    # A minimizer's parity can change only at a zero-sum odd substring.
    # Include all odd lengths through n+1 to cover the circle layer test.
    cuts = sorted({Fraction(k, d) for d in range(1, n + 2, 2) for k in range(d + 1)})
    for left, right in zip(cuts, cuts[1:]):
        # Every dyadic point strictly between zero and one has even denominator.
        denominator = 2
        while True:
            value = Fraction(int(denominator * left) + 1, denominator)
            if value < right:
                break
            denominator *= 2
        yield value.numerator, value.denominator - value.numerator


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("max_order", nargs="?", type=int, default=10)
    args = parser.parse_args()
    for length in range(2, args.max_order + 1, 2):
        cases = list(representative_tilts(length))
        orbits = list(necklaces(length))
        circles = list(necklaces(length + 1))
        for neg, pos in cases:
            verify(length, neg, pos, orbits, circles)
        print(f"order {length}: checked {len(cases)} slope intervals")
