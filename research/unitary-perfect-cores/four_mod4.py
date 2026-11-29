"""Certify that the odd powerful core must contain 11 to exact exponent two."""

from fractions import Fraction as F
from math import isqrt, prod


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


# Under 4|a and a>=8, the required core divisor ratio is at least 260/257.
# Simple 5 has multiplicity one. At most one core shift can be a multiple
# of 5. With that exception removed, if p=+/-2 mod 5 an exponent two is
# forbidden. For the upper bound the exceptional component's correction
# costs at most 1+1/17^2. When 11 has exponent larger than two, it must
# have exponent at least four because the simple 3 is already supplied by 5.
B = 2001
envelope = F(4 * B - 3, 4 * B - 5) * (1 + F(1, 11**4)) * (1 + F(1, 17**2))
for p in range(17, B, 2):
    if prime(p):
        envelope *= 1 + F(1, p ** (3 if p % 5 in (2, 3) else 2))
assert envelope < F(260, 257)
print("upper < 1.01166", envelope < F(101166, 100000))
print("required lower", F(260, 257))

# Thus 11^2||c, hence 61|c. For a=8 the entire remaining 2-adic budget
# of two is consumed by these two components. Their largest possible ratio
# falls strictly below the required lower bound.
assert prime(61) and 11**2 + 1 == 2 * 61
assert (1 + F(1, 11**2)) * (1 + F(1, 61**2)) < F(260, 257)

# At a=12 the core has at most six prime factors counted WITHOUT
# multiplicity, because every component contributes at least one two.
assert 2**12 + 1 == 17 * 241 and prime(241)
required = F(4160, 4097)
assert required == F(65, 64) / (1 + F(1, 2**12))


def component_bound(powers):
    return prod(1 + F(1, p**e) for p, e in powers)


# Core primes 11,17,61,241 are mandatory. If the 17 exponent is not
# two, it is even and at least four. The two largest optional ratios
# are bounded by those at 19^2 and 23^2.
assert component_bound([(11, 2), (17, 4), (61, 2), (241, 2),
                        (19, 2), (23, 2)]) < required
# Thus 17^2 is exact, forcing 29. At most one additional prime can occur.
assert 17**2 + 1 == 2 * 5 * 29 and prime(29)
# If 19^2 is not exact, either this last prime is at least 23 or its
# power is at least 19^3 > 23^2. Both yield the following bound.
assert component_bound([(11, 2), (17, 2), (61, 2), (241, 2),
                        (29, 2), (23, 2)]) < required
# The necessary 19^2 thus forces 181, a seventh odd core prime.
assert 19**2 + 1 == 2 * 181 and prime(181)

# In fact every completion with a>=12 has 17^2 or 19^2 as an exact
# core component. Here the prime budgets at 5 and 13 can each be used
# at most once; 3 and 7 are unavailable for all core shifts.
B = 1001
saturated = (3, 5, 7, 13)
ordinary = F(4 * B - 3, 4 * B - 5)
for p in range(11, B, 2):
    if p == 13 or not prime(p):
        continue
    start = 3 if p in (17, 19) else 2
    e = start
    while any(pow(p, e, q) == q - 1 for q in saturated):
        e += 1
    ordinary *= 1 + F(1, p**e)

# Verify that any exceptional component with a shift divisible by 5
# or 13 has its prime power at least as large as the stated cutoff.
for exceptional, threshold in ((5, 23**2), (13, 31**2)):
    for p in range(11, isqrt(threshold) + 1):
        if p == 13 or not prime(p):
            continue
        e = 3 if p in (17, 19) else 2
        while p**e < threshold:
            assert pow(p, e, exceptional) != exceptional - 1
            e += 1
    ordinary *= 1 + F(1, threshold)
assert ordinary < F(4160, 4097)
print("upper without both 17^2 and 19^2 < 1.015244",
      ordinary < F(1015244, 1000000))
