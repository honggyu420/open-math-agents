"""Fixed-core obstruction for N = 2^a * 3^7 * 11^2 * product(S).

The script excludes every a ≥ 1.
All dependencies are from the Python standard library. Computations use exact
integers/Fractions, and upper approximations are dyadics rounded upward.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, prod
from random import Random
prng = Random(264627)

def prime_screen(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n % q == 0:
            return n == q
    return all((pow(q, n - 1, n) == 1 for q in (2, 3, 5, 7, 11)))

@cache
def prime(n):
    if n < 4:
        return n >= 2
    if not prime_screen(n):
        return False
    # The Lucas prime test allows a different order witness for each prime divisor.
    divisors = set(factor(n - 1))
    for q in divisors:
        for base in range(2, 1000):
            if pow(base, n - 1, n) == 1 and gcd(pow(base, (n - 1) // q, n) - 1, n) == 1:
                break
        else:
            return False
    return True

def split(n):
    for q in range(2, 100):
        if n % q == 0:
            return q
    while True:
        x = prng.randrange(2, n - 1)
        y = x
        c = prng.randrange(1, n - 1)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(x - y, n)
        if d != n:
            return d

@cache
def factor(n):
    if n == 1:
        return ()
    if prime(n):
        return (n,)
    d = split(n)
    return tuple(sorted(factor(d) + factor(n // d)))

def completion(c, a):
    exps = {p: factor(c).count(p) for p in set(factor(c))}
    C = prod((p ** e + 1 for (p, e) in exps.items()))
    b = 2 ** a + 1
    pending = list(factor(C)) + list(factor(b))
    simple = set()
    while pending:
        p = pending.pop()
        if p != 2 and p not in exps and (p not in simple):
            simple.add(p)
            pending.extend(factor(p + 1))
    return C * b * prod((p + 1 for p in simple)) == 2 ** (a + 1) * c * prod(simple)

@cache
def could_be_prime(n):
    if n < 2:
        return False
    if n in (2, 3, 5, 7, 11):
        return True
    if any((n % p == 0 for p in (2, 3, 5, 7, 11))):
        return False
    (s, d) = (0, n - 1)
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 3, 5):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

@cache
def path_bound(p, three_free, depth=5):
    # A simple prime can have at most one supplier. Each next vertex is m*p-1.
    if depth == 0:
        return Fraction(p + 1, p - 1)
    stride = 2 if three_free else 6
    m = 4 if p % 3 == 2 and (not three_free) else 2
    while m < 30 and (not could_be_prime(m * p - 1)):
        m += stride
    q = m * p - 1
    step = Fraction(q + 1, q - 1)
    if m == 2:
        q2 = (m + stride) * p - 1
        step = max(path_bound(q, three_free, depth - 1), Fraction(q2 + 1, q2 - 1))
    return Fraction(p + 1, p) * step

def divisors(capacity, limit):
    items = [(1, ())]
    for (p, e) in sorted(Counter(capacity).items()):
        for (d, consumed) in items[:]:
            for i in range(1, e + 1):
                n = d * p ** i
                if n > limit:
                    break
                items.append((n, consumed + (p,) * i))
    return items

def exclude(cutoff, lower, seeds=(), marked=False):
    c = 264627
    horizon = 32 * cutoff
    core = dict(Counter(factor(c)))
    C = prod((p ** e + 1 for (p, e) in core.items()))
    capacity = Counter(core)
    forced = set()

    def take(q, v):
        if q == 2:
            return True
        if q not in core and q not in forced:
            forced.add(q)
            capacity[q] += 1
            if not all((take(x, n) for (x, n) in Counter(factor(q + 1)).items())):
                return False
        capacity[q] -= v
        return capacity[q] >= 0
    for (p, e) in Counter((*factor(C), *seeds)).items():
        if not take(p, e):
            return (True, 0)
    if marked:
        # One factor of 3 is assigned to the shifted Fermat terminal.
        if not take(3, 1):
            return True, 0
    known = set(core) | forced
    initial_ratio = Fraction(C, c) * prod((Fraction(p + 1, p) for p in forced))
    mersenne_tail = 1 / (1 - Fraction(4, 2 ** (horizon + 1).bit_length() - 2))
    beyond_horizon = Fraction(horizon + 2, horizon)
    mersennes = [(2 ** k - 1, ()) for k in range(2, horizon.bit_length() + 1) if 2 ** k - 1 <= horizon and 2 ** k - 1 not in known and could_be_prime(k) and could_be_prime(2 ** k - 1)]

    @cache
    def eligible_terminal(x):
        if x % 3 != 2 or x % 65536 != 1:
            return False
        largest_two_power = (x - 1) & -(x - 1)
        return pow(2, largest_two_power, x) == 1 and pow(2, 16384, x) != 1

    @cache
    def path_allowing_terminal(p, depth=5):
        if p % 3 == 2:
            return Fraction(p + 1, p)
        if depth == 0:
            return Fraction(p + 1, p - 1)

        def possible(multiplier):
            y = multiplier * p - 1
            return (y % 3 != 0 and (y % 3 != 2 or eligible_terminal(y))
                    and could_be_prime(y))

        m = 2
        while m < 34 and not possible(m):
            m += 2
        y = m * p - 1
        rest = Fraction(y + 1, y - 1)
        if m == 2:
            n = m + 2
            while n < 34 and not possible(n):
                n += 2
            z = n * p - 1
            rest = max(path_allowing_terminal(y, depth - 1), Fraction(z + 1, z - 1))
        return Fraction(p + 1, p) * rest

    @cache
    def options(budget):
        out = [(p, (), False) for p, _ in mersennes]
        for (d, consumed) in divisors(budget, (horizon + 1) // 2):
            if d == 1:
                continue
            if marked:
                x = 6 * d - 1
                if x <= horizon and x not in known and eligible_terminal(x) and could_be_prime(x):
                    out.append((x, consumed, True))
            n = 2 * d
            while n <= horizon + 1:
                if n - 1 not in known and could_be_prime(n - 1):
                    out.append((n - 1, consumed, False))
                n *= 2
        return sorted(out)
    # Upper dyadics are kept on a fixed grid, rounding every product upward.
    dyadic_scale = 1 << 192

    def round_up(q):
        return -(-q.numerator * dyadic_scale // q.denominator)

    def multiply_up(a, b):
        return (a * b + dyadic_scale - 1) // dyadic_scale

    @cache
    def bound_path(p, free):
        return round_up(path_bound(p, free))
    common = round_up(Fraction(2 ** lower + 1, 2 ** lower) * mersenne_tail)
    unknown_root_bound = round_up(beyond_horizon)

    def upper_excludes(i, budget, ratio, candidates):
        if marked:
            # Any smaller new prime would make the current abundancy at least two.
            i = max(i, ratio.numerator // (2 * ratio.denominator - ratio.numerator))
        remaining = Counter(budget)
        best = {q: [] for q in remaining}
        upper = common
        three_available = 3 in budget or (i < 3 and 3 not in known)
        for (p, consumed, terminal) in candidates:
            if p <= i:
                continue
            if terminal:
                cost = round_up(Fraction(p + 1, p))
            elif marked and not three_available:
                cost = round_up(path_allowing_terminal(p))
            else:
                cost = bound_path(p, three_available)
            if consumed:
                best[consumed[0]].append(cost)
            else:
                upper = multiply_up(upper, cost)
        for (q, e) in remaining.items():
            for cost in sorted(best[q] + [unknown_root_bound] * e, reverse=True)[:e]:
                upper = multiply_up(upper, cost)
        return ratio.numerator * upper < 2 * ratio.denominator * dyadic_scale

    count = 0

    def check_extensions(i, budget, ratio):
        nonlocal count
        count += 1
        if ratio >= 2:
            return True
        candidates = options(budget)
        if upper_excludes(i, budget, ratio, candidates):
            return True
        if not upper_excludes(cutoff, budget, ratio, candidates):
            return False
        (left, right) = (0, len(candidates))
        while right - left > 1:
            mid = (left + right) // 2
            if upper_excludes(candidates[mid][0], budget, ratio, candidates):
                right = mid
            else:
                left = mid
        boundary = candidates[right][0] if right < len(candidates) else cutoff
        for (p, consumed, terminal) in candidates:
            if p > boundary:
                break
            if p <= i:
                continue
            if p > cutoff:
                break
            new_capacity = list(budget)
            for q in consumed:
                new_capacity.remove(q)
            if not terminal:
                new_capacity.append(p)
            if not check_extensions(p, tuple(sorted(new_capacity)), ratio * Fraction(p + 1, p)):
                return False
        return True
    return (check_extensions(2, tuple(sorted(capacity.elements())), initial_ratio), count)
FERMAT_FACTORS = {3: [257], 4: [65537], 5: [641, 6700417], 6: [274177, 67280421310721], 7: [59649589127497217], 8: [1238926361552897], 9: [2424833], 10: [45592577], 11: [319489, 974849], 12: [114689], 13: [2710954639361]}

def checked(label, cutoff, lower, seeds=(), marked=False):
    (solved, states) = exclude(cutoff, lower, seeds, marked)
    assert solved
    print(f'{label}: excluded ({states} states)', flush=True)

def main():
    assert not any((completion(264627, a) for a in range(1, 97)))
    print('All exponents 1 through 96 excluded.', flush=True)
    checked('a odd', 3 * 10 ** 18, 80, [3])
    checked('a = 2 modulo 4', 3 * 10 ** 12, 36, [5])
    assert prime(17) and pow(2, 4, 17) == 16
    checked('v2(a) = 2', 3 * 10 ** 18, 80, [17])
    for (t, seeds) in FERMAT_FACTORS.items():
        assert all((prime(q) and pow(2, 2 ** t, q) == q - 1 for q in seeds))
        checked(f'v2(a) = {t}', 3 * 10 ** 15 if t == 3 else 3 * 10 ** 12, 64 if t == 3 else 36, seeds)
    checked('v2(a) >= 14', 3 * 10 ** 18, 160, marked=True)


if __name__ == '__main__':
    main()
