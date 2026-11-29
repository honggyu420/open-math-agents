"""Independent small-prime checks for the cyclic reciprocal distribution.

Requires Python 3.9+. The counting recurrence uses only integer arithmetic.
"""

from collections import Counter
from cmath import exp
from itertools import permutations, product
from math import factorial, pi


def direct_histogram(p, exponent, terminals):
    modulus = p**exponent
    free = [x for x in range(1, p) if x not in terminals]
    histogram = [0] * modulus
    for prefix in permutations(free):
        cycle = (*prefix, *terminals)
        shift = cycle[1:] + cycle[:1]
        total = sum(pow(a * b, -1, modulus) for a, b in zip(cycle, shift))
        histogram[total % modulus] += 1
    return histogram


def path_histogram(p, exponent, terminals):
    """Count paths s -> all free entries -> r, then include the final edge r -> s."""
    modulus = p**exponent
    r, s = terminals
    free = [x for x in range(1, p) if x not in terminals]
    inverses = [0] + [pow(x, -1, modulus) for x in range(1, p)]
    edges = [[a * b % modulus for b in inverses] for a in inverses]

    # Every partial path coefficient is at most len(free)!. Packed additions
    # therefore cannot carry to the next residue bin.
    width = factorial(len(free)).bit_length()
    bits = width * modulus
    mask = (1 << bits) - 1
    digit_mask = (1 << width) - 1

    def rotate(histogram, residue):
        delta = width * residue
        return (histogram << delta & mask) | (histogram >> (bits - delta))

    layer = {(0, s): 1}
    full = (1 << len(free)) - 1
    for _ in free:
        next_layer = {}
        for (visited, last), counts in layer.items():
            missing = full ^ visited
            while missing:
                bit = missing & -missing
                value = free[bit.bit_length() - 1]
                key = (visited | bit, value)
                next_layer[key] = next_layer.get(key, 0) + rotate(counts, edges[last][value])
                missing ^= bit
        layer = next_layer

    packed = sum(rotate(counts, (edges[last][r] + edges[r][s]) % modulus)
                 for (_, last), counts in layer.items())
    return [(packed >> (width * t)) & digit_mask for t in range(modulus)]


def check_moments_and_switches():
    primes = [13, 17, 19, 23]
    modulus = 10007**2
    for k in [1, 2, 3]:
        assert 2 * k * max(primes)**(2*k - 1) < modulus
        residues = {}
        for entries in product(primes, repeat=k):
            total = sum(pow(x, -1, modulus) for x in entries) % modulus
            multiset = tuple(sorted(entries))
            assert residues.setdefault(total, multiset) == multiset
        counts = Counter(sum(pow(x, -1, modulus) for x in entries) % modulus
                         for entries in product(primes, repeat=k))
        assert sum(c*c for c in counts.values()) <= factorial(k) * len(primes)**k

    # The circle has two consecutive switchable blocks and a fixed terminal pair.
    for modulus in (11, 11**2, 11**3):
        order = [8, 10, 9, 6, 5, 2, 1, 4, 7, 3]
        def edge_sum(entries):
            return sum(pow(x*y, -1, modulus)
                       for x, y in zip(entries, entries[1:] + entries[:1])) % modulus
        baseline = edge_sum(order)
        deltas = []
        for i in (0, 4):
            a, b, c, d = (pow(x, -1, modulus) for x in order[i:i+4])
            deltas.append((a-d)*(c-b) % modulus)
        means = []
        for switches in product((0, 1), repeat=2):
            variant = order.copy()
            for i, active in enumerate(switches):
                if active:
                    start = 4*i
                    variant[start+1], variant[start+2] = variant[start+2], variant[start+1]
            shifted = (edge_sum(variant) - baseline) % modulus
            assert shifted == sum(d*s for d, s in zip(deltas, switches)) % modulus
            means.append(exp(2j*pi*shifted/modulus))
        predicted = (1 + exp(2j*pi*deltas[0]/modulus)) * (1 + exp(2j*pi*deltas[1]/modulus)) / 4
        assert abs(sum(means)/4 - predicted) < 1e-12


def run():
    check_moments_and_switches()
    for p in [5, 7, 11]:
        for k in [1, 2, 3]:
            for ends in [(p - 2, p - 1), (p - 1, 2)]:
                exact = direct_histogram(p, k, ends)
                assert path_histogram(p, k, ends) == exact
                assert path_histogram(p, k, ends[::-1]) == exact

    # OEIS A346387 starts at the second prime, p=3. The first entry is zero.
    for p, expected_zero in [(3, 0), (5, 1), (7, 1), (11, 323),
                             (13, 21615), (17, 301654585)]:
        counts = path_histogram(p, 2, (p - 2, p - 1))
        assert counts[0] == expected_zero
        assert sum(counts) == factorial(p - 3)
        print(f"p={p:2d}  zero-count={counts[0]}  occupied bins={sum(bool(c) for c in counts)}/{p*p}")

    p, k, ends = 13, 3, (4, 11)
    cube = path_histogram(p, k, ends)
    square = path_histogram(p, k - 1, ends)
    assert [sum(cube[r::p**2]) for r in range(p**2)] == square
    assert all(cube) and sum(cube) == factorial(p-3)
    print(f"p={p}  modulus={p**k}  ends={ends}  counts range {min(cube)}..{max(cube)}")
    print("Moment, switch, exhaustive, recurrence, orientation, projection and OEIS checks passed.")


if __name__ == "__main__":
    run()
