"""Glue veto-free five-block masks to the complete eight layer and integrate their density."""
from functools import lru_cache
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, prod
import random

from check_clone_stable_eight import clusters, variant
from check_contextual_seven import TARGETS, contextual_low
from check_prime_selector_five_runs import blocks
from check_prime_selector_five_table import choose_mask, classify
from universal_eight import make_selector, table_id


def make_election():
    table_data = variant()
    endpoint = table_data[0]
    base = make_selector(table_data=table_data)

    @lru_cache(maxsize=100000)
    def witnessed(m, s):
        return any(contextual_low(m, q) != choose_mask(m, q) for q in combinations(s, 5))

    def old_five(m, runs):
        right_ends = tuple(run[-1] for run in runs)
        winning = classify(m, right_ends)
        right = right_ends[winning]
        for x in runs[winning][:-1]:
            offsets = tuple(sorted((y - right) % m for y in right_ends + (x,)))
            replacement = offsets[1:]
            if not replacement[classify(m, replacement)] % 2:
                continue
            k = max(range(6), key=lambda i: 7 * offsets[i] - i * m)
            pos = table_id(m, (x, *right_ends))
            if (endpoint[pos // 4] >> (2 * (pos % 4) + k % 2)) & 1:
                return x % m
        return right % m

    @lru_cache(maxsize=100000)
    def elect(m, s):
        runs = blocks(m, s)
        if len(s) <= 7 or len(runs) <= 3:
            return base(m, s)
        first = next((y for x, y in zip(s, s[1:] + s[:1]) if 15 * ((y-x) % m) > 14 * m), None)
        if first is not None:
            return first
        if len(runs) == 5 and not witnessed(m, s):
            return old_five(m, runs)
        groups = clusters(m, s, 10**7)
        if groups is None:
            return base(m, s) if len(s) == 8 else None
        reps = tuple(sorted(g[0] for g in groups))
        # Eight distinct representatives which do not meet the higher priorities.
        w = base(m, reps) if reps == s else elect(m, reps)
        winning = next(g for g in groups if g[0] == w)
        cap = 7 - (len(s) - len(winning))
        if cap < 1:
            return winning[0]
        reduced = tuple(sorted((set(s) - set(winning)) | set(winning[:cap])))
        w = base(m, reduced)
        assert w in winning
        return w

    return elect


def positive_compositions(k, n):
    if n == 1:
        if k >= 1:
            yield (k,)
        return
    for length in range(1, k-n+2):
        for tail in positive_compositions(k-length, n-1):
            yield (length,) + tail


def parity_count(lengths):
    by_weight = [1, 0, 0, 0, 0, 0]
    for length, parity in zip(lengths, (0, 1, 1, 0, 1)):
        by_weight = [sum(by_weight[h-j] * comb(length,j)
                         for j in range(parity, min(length,h)+1, 2)) for h in range(6)]
    return by_weight[5]


def gap_lengths(pattern, fractions, scale):
    xs = [0, *sorted(b * scale + f for b, f in zip(pattern, fractions)), 15 * scale]
    return tuple(y-x for x, y in zip(xs, xs[1:]))


def coefficient(pattern):
    vertices = [gap_lengths(pattern, [int(j < i) for i in range(1, 5)], 1) for j in range(5)]

    @lru_cache(maxsize=None)
    def value(n, powers):
        if n == 0:
            return int(not any(powers))
        count = value(n-1, powers)
        for i, e in enumerate(powers):
            if e and vertices[n-1][i]:
                child = powers[:i] + (e-1,) + powers[i+1:]
                count += vertices[n-1][i] * value(n, child)
        return count
    return lambda powers: value(5, powers)


def expected_occurrences(k, d):
    get = [coefficient(target) for target in TARGETS]
    numerator = 0
    for a in positive_compositions(k, 5):
        e = tuple(d*x-1 for x in a)
        numerator += parity_count(a) * sum(fun(e) for fun in get)
    return Fraction(k*numerator, comb(k, 5)*15**(d*k-1))


def finite_difference_check(k):
    # Compute the same volume from the leading coefficient of an Ehrhart sum.
    degree = 2*k-1
    weight = factorial(2*k-5)
    cases = []
    for a in positive_compositions(k, 5):
        e = tuple(2*x-1 for x in a)
        multiplier = parity_count(a)*weight//prod(factorial(v) for v in e)
        if multiplier:
            cases.append((e, multiplier))
    values = []
    for q in range(degree+1):
        value = 0
        for target in TARGETS:
            for f in combinations(range(1, q), 4):
                gaps = gap_lengths(target, f, q)
                value += sum(h*prod(g**p for g, p in zip(gaps, e)) for e,h in cases)
        values.append(value)
    while len(values) > 1:
        values = [v-u for u,v in zip(values, values[1:])]
    return Fraction(k*values[0], comb(k,5)*weight*15**degree)


def physical_checks():
    elect = make_election()
    rng = random.Random(314839)
    counts = {}
    checked = 0
    m = 100000003
    for trial in range(3000):
        size = rng.randint(8, 14)
        if trial % 2:
            s = tuple(sorted(rng.sample(range(10000,m-10000), size)))
        else:
            c = rng.randint(5,8)
            centers = sorted(rng.sample(range(10000,m-10000),c))
            s = tuple(sorted(x+2*i for x in centers for i in range(1+rng.randrange(3))))
        if min((y-x) % m for x,y in zip(s,s[1:]+s[:1])) < 2:
            continue
        w = elect(m, s)
        if w is None:
            continue
        tag = (len(blocks(m,s)), len(s)>8)
        counts[tag] = counts.get(tag,0)+1
        for i, x in enumerate(s):
            if x != w:
                v = elect(m, s[:i]+s[i+1:])
                assert v is not None and (v-x)%m%2 == (w-x)%m%2
                checked += 1
    print('joint selector direct checks',checked, 'by odd gaps and size>8', sorted(counts.items()), flush=True)


if __name__ == '__main__':
    for k in (9, 10, 11, 12):
        plain = expected_occurrences(k, 1)
        binary = expected_occurrences(k, 2)
        total = (comb(k,1) + comb(k,3) + comb(k,5)*(1-binary))/2**(k-1)
        print(k, 'mask and binary witness expectations', plain, binary, 'whole-layer lower bound', float(total), flush=True)
        if k == 9:
            assert binary == finite_difference_check(k) == Fraction(1322195088420266803,689682877349853515625)
    physical_checks()
