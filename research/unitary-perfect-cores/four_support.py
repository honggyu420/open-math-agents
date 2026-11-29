"""Check the five rational bounds in the four-simple-prime theorem."""

from fractions import Fraction as F
from math import prod


def bound(B, a, correction_primes, cubics=()):
    earlier_primes = (3, 5, 7, 11, 13, 17, 19)
    assert B in (11, 23)
    tail = F(4 * B - 3, 4 * B - 5)
    baseline = tail * prod(1 + F(1, q ** (3 if q in cubics else 2))
                           for q in earlier_primes if q < B)
    corrections = prod(F(q * (q + 1), q * q + 1) for q in correction_primes)
    return (1 + F(1, 2**a)) * baseline * corrections


for case in ((11, 5, (5, 7, 11, 13)), (11, 5, (3, 7, 11, 13)),
             (11, 5, (3, 5, 13, 19)), (23, 8, (3, 5, 7, 23)),
             (23, 8, (3, 5, 7, 19), (13, 17))):
    value = bound(*case)
    print(value)
    assert value < 2
