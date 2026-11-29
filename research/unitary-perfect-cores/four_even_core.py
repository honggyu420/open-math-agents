"""Exact inequality for four simple odd primes and a square repeated part."""
from fractions import Fraction
from math import isqrt, prod

cutoff = 403
primes = [q for q in range(17, cutoff, 4)
          if all(q % d for d in range(2, isqrt(q) + 1))]
tail = Fraction(4 * cutoff - 3, 4 * cutoff - 5)
bound = Fraction(257, 256) * tail * prod(Fraction(q*q+1, q*q) for q in primes)
assert bound < Fraction(65, 64)
print("upper bound for (1+2^-a) C/c:", bound)
