"""Independent fixed-cutoff certificate for the exact odd powerful core 3²·5²."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def odd_factors(n):
    while n % 2 == 0:
        n //= 2
    result = Counter()
    for d in range(3, n + 1, 2):
        while n % d == 0:
            result[d] += 1
            n //= d
        if n == 1:
            break
    return result


def audit(B, a_min):
    # 10*26 contributes one 5 and one 13. The mandatory prime 13
    # supplies 7, and the mandatory prime 7 supplies only twos.
    initial = Counter({3: 2, 5: 1})
    candidates = [p for p in range(11, B + 1) if p != 13 and prime(p)]
    needs = {p: odd_factors(p + 1) for p in candidates}
    initial_ratio = Fraction(260, 225) * Fraction(14, 13) * Fraction(8, 7)
    seed_bound = Fraction(2**a_min + 1, 2**a_min)

    # For Mersenne roots strictly above B, include all possible exponents,
    # including composite ones. For k>=J, sum 2/(2^k-2)<=4/(2^J-2).
    # The product of 1+x_i is at most 1/(1-sum(x_i)).
    J = (B + 1).bit_length()
    tail_mersenne = Fraction(1, 1 - Fraction(4, 2**J - 2))

    @cache
    def supplier_bound(q, number):
        factors = []
        p = B + 1
        while len(factors) < number:
            if prime(p) and (p + 1) % q == 0:
                factors.append(Fraction(p + 1, p - 1))
            p += 1
        return prod(factors, start=Fraction(1))

    examined = 0
    abundant = 0
    max_upper = (Fraction(0), ())

    def visit(i, remaining, chosen, ratio):
        nonlocal examined, abundant, max_upper
        if i == len(candidates):
            examined += 1
            if ratio >= 2:
                abundant += 1
                return
            end = prod((supplier_bound(q, n) for q, n in remaining.items()),
                       start=tail_mersenne)
            upper = seed_bound * ratio * end
            max_upper = max(max_upper, (upper, chosen))
            return
        p = candidates[i]
        visit(i + 1, remaining, chosen, ratio)
        if all(remaining[q] >= m for q, m in needs[p].items()):
            updated = remaining - needs[p]
            updated[p] += 1
            visit(i + 1, updated, chosen + (p,), ratio * Fraction(p + 1, p))

    visit(0, initial, (7, 13), initial_ratio)
    return examined, abundant, max_upper


if __name__ == "__main__":
    import sys

    B, a_min = map(int, sys.argv[1:])
    total, abundant, (upper, witness) = audit(B, a_min)
    print("cutoff", B, "a_min", a_min, "possible low supports", total,
          "overabundant", abundant, "max upper bound", str(upper), float(upper),
          "maximizing support", sorted(witness))
    assert upper < 2
