"""Exclude N = 2^a * 5^2 * 11^2 * product(S) from being unitary perfect.

Run with Python 3.9 or later. All decision-making uses exact arithmetic.
See proof_3025.md for the path bounds and the exhaustiveness argument.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import prod


CORE = 3025
CORE_SHIFT = 3172
FORCED = {3, 7, 13, 31, 61}
UNAVAILABLE = FORCED | {5, 11}
CUTOFF = 3_000_000_000
HORIZON = 32 * CUTOFF
LOWER = 36


def prime_factors(n):
    """Return the prime divisors with multiplicity, by trial division."""
    factors = []
    q = 2
    while q * q <= n:
        while n % q == 0:
            factors.append(q)
            n //= q
        q = 3 if q == 2 else q + 2
    if n > 1:
        factors.append(n)
    return factors


def small_solution(a):
    seed = 2**a + 1
    pending = prime_factors(seed * CORE_SHIFT)
    simple = set()
    while pending:
        p = pending.pop()
        if p in {2, 5, 11} or p in simple:
            continue
        simple.add(p)
        pending.extend(prime_factors(p + 1))
    return CORE_SHIFT * seed * prod(p + 1 for p in simple) == 2**(a + 1) * CORE * prod(simple)


@cache
def could_be_prime(n):
    """Reject only explicit divisibility or strong compositeness witnesses."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11):
        if n % p == 0:
            return n == p
    s, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        s += 1
    for base in (2, 3, 5):
        x = pow(base, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def telescope(p):
    return Fraction(p + 1, p - 1)


@cache
def path_bound(p, three_free, depth=5):
    if depth == 0:
        return telescope(p)
    if three_free:
        smallest, stride = 2, 2
    elif p % 3 == 2:
        smallest, stride = 4, 6
    else:
        smallest, stride = 2, 6
    m = smallest
    while m < 30 and not could_be_prime(m * p - 1):
        m += stride
    q = m * p - 1
    rest = telescope(q)
    if m == 2:
        later = (m + stride) * p - 1
        rest = max(path_bound(q, three_free, depth - 1), telescope(later))
    return Fraction(p + 1, p) * rest


def divisors_with_factors(capacities):
    divisors = [(1, ())]
    for q, e in sorted(Counter(capacities).items()):
        for d, used in list(divisors):
            n = d
            for i in range(1, e + 1):
                n *= q
                if 2 * n > HORIZON + 1:
                    break
                divisors.append((n, used + (q,) * i))
    return divisors


@cache
def possible_roots(capacities):
    roots = []
    for d, used in divisors_with_factors(capacities):
        n = 2 * d
        while n <= HORIZON + 1:
            p = n - 1
            if p not in UNAVAILABLE and could_be_prime(p):
                roots.append((p, used))
            n *= 2
    return sorted(roots)


def exclude(three_free, seed_five, exceptional_seed):
    capacities = [5, 5, 11, 11]
    if three_free:
        capacities.append(3)
    if seed_five:
        capacities.remove(5)

    initial = Fraction(CORE_SHIFT, CORE) * prod(Fraction(p + 1, p) for p in FORCED)
    binary = Fraction(2**LOWER + 1, 2**LOWER)
    first_exponent = (HORIZON + 1).bit_length()
    mersenne_tail = 1 / (1 - Fraction(4, 2**first_exponent - 2))
    beyond_horizon = telescope(HORIZON + 1)
    states = 0

    def roots_for(cap):
        roots = possible_roots(cap)
        if exceptional_seed:
            return [(p, used) for p, used in roots if p % 3 != 2 or p % 8 == 1]
        return roots

    def below_target(scanned, cap, roots, ratio):
        counts = Counter(cap)
        choices = {q: [] for q in counts}
        bound = mersenne_tail
        for p, used in roots:
            if p <= scanned:
                continue
            cost = path_bound(p, 3 in cap)
            if not used:
                bound *= cost
            else:
                choices[used[0]].append(cost)
        for q, count in counts.items():
            options = choices[q] + [beyond_horizon] * count
            bound *= prod(sorted(options, reverse=True)[:count])
        return ratio * binary * bound < 2

    def walk(scanned, cap, ratio):
        nonlocal states
        states += 1
        if ratio >= 2:
            return True
        roots = roots_for(cap)
        if below_target(scanned, cap, roots, ratio):
            return True
        # This branch contains no further selected primes <= CUTOFF.
        if not below_target(CUTOFF, cap, roots, ratio):
            return False
        for p, used in roots:
            if p <= scanned:
                continue
            if p > CUTOFF:
                break
            remaining = list(cap)
            for q in used:
                remaining.remove(q)
            if not (exceptional_seed and p % 3 == 2):
                remaining.append(p)
            if not walk(p, tuple(sorted(remaining)), ratio * Fraction(p + 1, p)):
                return False
        return True

    answer = walk(2, tuple(sorted(capacities)), initial)
    return answer, states


def main():
    small = [a for a in range(1, LOWER) if small_solution(a)]
    print(f'Solutions with 1 <= a < {LOWER}: {small}')
    assert not small
    no_three = Fraction(4096, 3025) * Fraction(33, 32) * Fraction(63, 61)
    no_three *= prod(telescope(p) for p in (19, 23, 29, 31))
    assert no_three < 2
    print(f'Without 3 and for a >= 5: abundancy <= {no_three} < 2')
    for description, arguments in [
        ('a odd', (False, False, False)),
        ('a = 2 mod 4', (True, True, False)),
        ('a = 0 mod 4', (True, False, True)),
    ]:
        answer, states = exclude(*arguments)
        assert answer
        print(f'{description}, a >= {LOWER}: excluded ({states} search states)')


if __name__ == '__main__':
    main()
