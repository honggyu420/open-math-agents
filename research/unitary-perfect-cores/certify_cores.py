"""Exhaust all odd powerful cores with at least two primes up to a specified bound."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, prod


@cache
def factor(n):
    """Trial division, returning (prime, exponent) pairs."""
    if n < 1:
        raise ValueError("a positive integer is required")
    result = []
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            result.append((p, e))
        p = 3 if p == 2 else p + 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


def prime(n):
    return n >= 2 and factor(n) == ((n, 1),)


def core_shift(core):
    return prod(q ** e + 1 for q, e in core)


def finite_completion(c, a):
    """At fixed exponents the seed and its shifted-prime closure force the tail."""
    core = dict(factor(c))
    shift = core_shift(core.items())
    binary = 2 ** a + 1
    pending = [p for p, _ in factor(binary * shift)]
    tail = set()
    while pending:
        p = pending.pop()
        if p == 2 or p in core or p in tail:
            continue
        tail.add(p)
        pending.extend(q for q, _ in factor(p + 1))
    n = 2 ** a * c * prod(tail)
    if shift * binary * prod(p + 1 for p in tail) == 2 * n:
        return n
    return None


@cache
def chain_roots(q, cutoff, capacity):
    # Each such root is a different odd prime of the form 2*k*q-1.
    k = (cutoff + 1) // (2 * q) + 1
    upper = Fraction(1)
    for _ in range(capacity):
        while not prime(2 * k * q - 1):
            k += 1
        p = 2 * k * q - 1
        upper *= Fraction(p + 1, p - 1)
        k += 1
    return upper


@cache
def mersenne_roots(cutoff, known):
    upper = Fraction(1)
    # These are all exponents below 23 giving a prime (2**11-1=23*89).
    for k in (2, 3, 5, 7, 13, 17, 19):
        p = 2 ** k - 1
        if p > cutoff and p not in known:
            upper *= Fraction(p + 1, p - 1)
    excess_sum = Fraction(8, 3 * (2 ** 23 - 2))
    return upper / (1 - excess_sum)


def excludes_class(c, residue, period, cutoff, lower=16):
    """Return True only if no completion exists for any a in this class."""
    core = dict(factor(c))
    shift = core_shift(core.items())
    supply = Counter(dict(factor(shift)))
    # This gcd divides 2**a+1 for every a congruent to residue modulo period.
    common = gcd(2 ** residue + 1, 2 ** period - 1)
    for q in range(3, cutoff + 1, 2):
        while common % q == 0:
            common //= q
            supply[q] += 1
    capacity = Counter(core)
    forced = set()

    def consume(q, amount):
        if q == 2:
            return True
        if q not in core and q not in forced:
            forced.add(q)
            capacity[q] += 1
            for smaller, needed in factor(q + 1):
                if not consume(smaller, needed):
                    return False
        capacity[q] -= amount
        return capacity[q] >= 0

    if any(not consume(q, amount) for q, amount in supply.items()):
        return True
    known = tuple(sorted(forced.union(core)))
    candidates = [p for p in range(3, cutoff + 1, 2) if p not in known and prime(p)]
    odd_ratio = Fraction(shift, c) * prod(Fraction(p + 1, p) for p in forced)
    binary_bound = Fraction(2 ** lower + 1, 2 ** lower)

    def excluded(i, scanned, ratio):
        if ratio >= 2:
            return True
        bound = binary_bound * ratio * mersenne_roots(scanned, known)
        for q, number in capacity.items():
            if number:
                bound *= chain_roots(q, scanned, number)
        if bound < 2:
            return True
        while i < len(candidates):
            p = candidates[i]
            i += 1
            required = {q: e for q, e in factor(p + 1) if q != 2}
            if any(capacity[q] < e for q, e in required.items()):
                continue
            if not excluded(i, p, ratio):
                return False
            capacity.subtract(required)
            capacity[p] = 1
            include_excluded = excluded(i, p, ratio * Fraction(p + 1, p))
            del capacity[p]
            capacity.update(required)
            return include_excluded
        if scanned < cutoff:
            return excluded(i, cutoff, ratio)
        return False

    return excluded(0, 2, odd_ratio)


def surviving_residues(c, coarse, fine):
    residues4 = {r for r in range(4) if not excludes_class(c, r, 4, coarse)}
    residues60 = [r for r in range(60)
                  if r % 4 in residues4 and not excludes_class(c, r, 60, coarse)]
    return [r for r in residues60 if not excludes_class(c, r, 60, fine)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    parser.add_argument("--coarse", type=int, default=300)
    parser.add_argument("--fine", type=int, default=3000)
    args = parser.parse_args()
    count = 0
    unresolved = []
    small_solutions = []
    for c in range(225, args.limit + 1, 2):
        core = factor(c)
        if len(core) < 2 or any(e < 2 for _, e in core):
            continue
        count += 1
        for a in range(1, 16):
            n = finite_completion(c, a)
            if n is not None:
                small_solutions.append((c, a, n))
        residues = surviving_residues(c, args.coarse, args.fine)
        if residues:
            unresolved.append(c)
            print(c, "unresolved residues modulo 60:", *residues, flush=True)
    print("eligible cores:", count)
    print("solutions with 1 <= a <= 15:", small_solutions)
    print("cores still open for a >= 16:", len(unresolved), unresolved)
