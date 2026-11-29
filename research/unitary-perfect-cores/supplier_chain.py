"""Exact upper bounds for a supplier chain with at most three other simple primes."""
from fractions import Fraction as Q
from math import isqrt, prod

B = 201
primes = [q for q in range(3, B, 2) if all(q % d for d in range(2, isqrt(q) + 1))]
baseline = Q(4*B-3, 4*B-5) * prod(1+Q(1, q*q) for q in primes)
corrections = [Q(q*(q+1), q*q+1) for q in (3, 5, 7)]
cases = [
    ("p >= 127", 3, Q(33,32) * Q(128,126)),
    ("at most two off-path primes", 2, Q(33,32) * Q(32,30)),
    ("p=31, no supplier on path", 3, Q(129,128) * Q(32,31)),
    ("p=31, first supplier >= 123", 3, Q(257,256) * Q(32,31) * Q(124,122)),
    ("p=31, first supplier 61", 3, Q(257,256) * Q(32,31) * Q(62,61) * Q(488,486)),
]
for name, size, path_and_binary in cases:
    bound = baseline * prod(corrections[:size]) * path_and_binary
    assert bound < 2
    upper = (10**6 * bound.numerator + bound.denominator - 1) // bound.denominator
    print(name, "upper =", f"{upper // 10**6}.{upper % 10**6:06d}")
