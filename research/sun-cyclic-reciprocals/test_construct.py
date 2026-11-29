"""Tests for arbitrary targets and ordered terminal pairs. Run with Python 3.9+."""

from itertools import permutations
from random import Random

from construct import FiniteCertificate, coverage, is_prime, tiny, witness


def direct(order, p):
    """Independent computation using the inverse of each adjacent product."""
    return sum(pow(x * y, -1, p * p) for x, y in zip(order, order[1:] + order[:1])) % (p * p)


def check_witness(p, target, ends=None):
    result = witness(p, target, ends)
    assert sorted(result) == list(range(1, p))
    assert tuple(result[-2:]) == (ends if ends is not None else (p - 2, p - 1))
    assert direct(result, p) == target % (p * p)


def check_tiny_primes():
    for p in (5, 7):
        for ends in permutations(range(1, p), 2):
            free = [x for x in range(1, p) if x not in ends]
            attainable = {direct(list(q + ends), p) for q in permutations(free)}
            assert tiny(p, ends) == attainable
            for target in range(p * p):
                if target in attainable:
                    check_witness(p, target, ends)
                else:
                    assert witness(p, target, ends) is None
        assert len(tiny(p)) == {5: 2, 7: 24}[p]


def check_finite_primes(rng):
    # For the first prime with full coverage, brute force Sun's pair and
    # reconstruct every target at every ordered pair, including both orientations.
    p = 11
    ends = (p - 2, p - 1)
    assert {direct(list(q + ends), p) for q in permutations(range(1, p - 2))} == set(range(p * p))
    for ends in permutations(range(1, p), 2):
        for target in range(p * p):
            check_witness(p, target, ends)

    for p in range(11, 283):
        if not is_prime(p):
            continue
        certificate = FiniteCertificate(p)
        proof = certificate.check_all_ends()
        if p < 59:
            worst = {11: 7, 13: 3}.get(p, 1)
            assert f"at most {worst} base permutations" in proof
        else:
            assert proof == "three disjoint intervals"
        assert coverage(p) == {11: 4, 13: 2}.get(p, 1)
        for ends in [None, (1, p - 1), (p - 1, 2), tuple(rng.sample(range(1, p), 2))]:
            for target in (0, -1, p, p * p + 1, rng.randrange(p * p)):
                check_witness(p, target, ends)


def check_large_primes(rng):
    # Include the first prime under the analytic bound, changes in binary length,
    # complementary endpoints whose forbidden labels coincide, and high carries.
    for p in (283, 293, 383, 509, 521, 1021, 1031, 2053, 8191, 16411, 65537):
        assert is_prime(p)
        cases = [(0, None), (p - 1, (2, p - 2)), (p, (p - 1, 2)),
                 (p * p - 1, (1, 2)), (rng.randrange(p * p), tuple(rng.sample(range(1, p), 2)))]
        for target, ends in cases:
            check_witness(p, target, ends)


def check_invalid_input():
    for p, ends in [(9, None), (3, None), (17, (2, 2)), (17, (17, 3)), (17, (0, 2))]:
        try:
            witness(p, 0, ends)
        except ValueError:
            continue
        raise AssertionError(f"accepted invalid inputs p={p}, ends={ends}")


if __name__ == "__main__":
    rng = Random(113)
    check_tiny_primes()
    check_finite_primes(rng)
    check_large_primes(rng)
    check_invalid_input()
    print("Passed all finite certificates, all targets and ordered pairs at p=11,"
          " and witness checks through p=65537.")
