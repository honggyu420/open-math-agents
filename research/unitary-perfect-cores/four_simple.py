"""Rational certificate for S={3,5,7,13} and a congruent to 2 modulo 4.

All bounds are rounded UP to integer multiples of 10^-22.  Prime exponents
are bounded below by the first exponent whose shift avoids saturated primes.
"""
from fractions import Fraction
from math import isqrt, prod

BOUND = 250_001
SCALE = 10**22


def ceil_div(x, y):
    return (x + y - 1) // y


def primes_through(limit):
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes(1 + (limit - p*p) // p)
    return [q for q in range(11, limit + 1, 2) if q != 13 and sieve[q]]


def min_exp(q, saturated, minimum=2):
    e = minimum
    while any(pow(q, e, r) == r - 1 for r in saturated):
        e += 1
    return e


def abundance_bound(components):
    """Upper bound for the small-prime abundance and the unexamined tail."""
    z = SCALE
    for n in components:
        z = ceil_div(z * (n + 1), n)
    # sum_{odd q>B} q^-2 < integral_{B}^infty x^-2 dx/2 < 1/(2*(B-1)).
    # 1+x <= (1-x)^-1, product (1-x_i) >= 1-sum(x_i).
    return Fraction(z * (2*BOUND - 2), SCALE * (2*BOUND - 3))


def short(x):
    return f'{ceil_div(x.numerator*10**9,x.denominator)/10**9:.9f}'


def main():
    primes = primes_through(BOUND)
    common = (3, 5, 7)
    # For a=14 the 2-adic budget is 8; only the eight best components matter.
    leading = sorted(q**min_exp(q, common) for q in primes)[:8]
    assert leading[-1] < BOUND**2
    small = (1 + Fraction(1, 2**14)) * prod(1+Fraction(1, n) for n in leading)
    assert small < Fraction(65, 64)
    print('a=14 upper bound on (1+2^-a)C/c:', short(small))

    saturated = (*common, 13)
    ordinary = {q: q**min_exp(q, saturated) for q in primes}
    ordinary_bound = abundance_bound(ordinary.values())
    assert ordinary_bound * (1 + Fraction(1, 2**18)) < Fraction(65, 64)
    print('C/c for binary 5 and 13:', short(ordinary_bound))

    # Remove the one possible exception supplying 13, then increase its
    # contribution by at most the indicated multiplicative ratio. Here the
    # exact component 31^2 is assumed absent. Beyond B the ratio is at most
    # 1 + B^-2. Every selected component, or its absence, is covered below.
    largest = 1 + Fraction(1, BOUND**2)
    for q in primes:
        m = q**min_exp(q, common, 3 if q == 31 else 2)
        n = ordinary[q]
        largest = max(largest, Fraction((m+1)*n, m*(n+1)))
    no31 = ordinary_bound * largest
    assert no31 * (1 + Fraction(1, 2**22)) < Fraction(65, 64)
    print('C/c without exact 31^2:', short(no31))

    # The 31^2 shift uses the only 13.  Both 29^2 and 41^2 are now forced.
    components = dict(ordinary)
    components[31] = 31**2
    for q in (29, 41):
        m = q**min_exp(q, saturated, 3)
        n = components[q]
        bound = abundance_bound(components.values()) * Fraction((m+1)*n, m*(n+1))
        assert bound * (1 + Fraction(1, 2**22)) < Fraction(65, 64)
        print(f'C/c without exact {q}^2:', short(bound))

    # 41^2+1 = 2*29^2 consumes the entire supply of 29.  No other component
    # can use 29, and all components other than 31^2 avoid 13 too.
    assert 41**2+1 == 2*29**2
    for q in primes:
        if q not in (31, 41):
            components[q] = q**min_exp(q, (*saturated, 29))
    final = abundance_bound(components.values())
    assert final * (1 + Fraction(1, 2**22)) < Fraction(65, 64)
    print('C/c with 29 saturated:', short(final))


if __name__ == '__main__':
    main()
