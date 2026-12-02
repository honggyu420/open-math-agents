"""Check signed incidence bases against complete loop-retained run-sweep solutions."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache

from check_matching_run_recursion import RunRecursion


def det(matrix):
    n = len(matrix)
    if not n:
        return 1
    sign, divisor = 1, 1
    for j in range(n - 1):
        pivot = next((r for r in range(j, n) if matrix[r][j]), None)
        if pivot is None:
            return 0
        if j != pivot:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            sign = -sign
        entry = matrix[j][j]
        for r in range(j + 1, n):
            for c in range(j + 1, n):
                num = entry * matrix[r][c] - matrix[r][j] * matrix[j][c]
                assert num % divisor == 0
                matrix[r][c] = num // divisor
        divisor = entry
    return sign * matrix[-1][-1]


def run(n, distribution_check=False):
    m, mask = n + 1, (1 << (n + 1)) - 1
    def canon(x):
        return min(((x << j) & mask) | (x >> (m - j)) for j in range(m))
    endpoints = [(canon(2 * w), canon(2 * w + 1)) for w in range(1 << n)]
    signed = Counter()
    for w, pair in enumerate(endpoints):
        signed[pair] += (-1) ** sum((w >> j) & 1 for j in range(1, n, 2))

    @lru_cache(None)
    def minor(lower, upper):
        return det([[signed[a, b] for b in upper] for a in lower])

    distribution = Counter()
    for matching in RunRecursion(n).generate():
        by_weight = defaultdict(list)
        while matching:
            low = matching & -matching
            w = low.bit_length() - 1
            by_weight[bin(w).count('1') + 1].append(endpoints[w])
            matching -= low
        failed = []
        for k, pairs in sorted(by_weight.items()):
            lower = tuple(sorted(a for a, _ in pairs))
            upper = tuple(sorted(b for _, b in pairs))
            if minor(lower, upper) == 0:
                failed.append(k)
        distribution[tuple(failed)] += 1
    print(f'n={n} integrating={sum(distribution.values())} all layer minors nonzero={distribution[()]}', flush=True)
    print(f'  failed downward layers and counts: {dict(sorted(distribution.items()))}', flush=True)
    if distribution_check:
        assert n <= 6
        by_status = Counter()
        vertices = sorted(set(x for pair in endpoints for x in pair))
        evens = [x for x in vertices if bin(x).count('1') % 2 == 0]
        odds = [x for x in vertices if x not in set(evens)]
        for matching in RunRecursion(n).reference_matchings():
            upward = []
            image = {}
            sign = 1
            for w in matching:
                x, y = endpoints[w]
                upward.append(x)
                sign *= (-1) ** sum((w >> j) & 1 for j in range(1, n, 2))
                if x in evens:
                    image[x] = y
                else:
                    image[y] = x
            permsign = (-1) ** sum(image[x] > image[y] for x in evens for y in evens if x < y)
            by_status[tuple(sorted(upward))] += permsign * sign
        signed_total = sum(by_status.values())
        @lru_cache(None)
        def period(x):
            return sum(canon(y) == x for y in range(1 << m))
        @lru_cache(None)
        def projection(x, y):
            return sum(Fraction(m * signed[x, z] * signed[y, z], period(x) * period(z))
                       for z in vertices if signed[x, z] and signed[y, z])
        def rational_det(rows):
            if not rows:
                return 1
            matrix = [[projection(x, y) for y in rows] for x in rows]
            from math import gcd
            scale = 1
            for row in matrix:
                for x in row:
                    scale = scale * x.denominator // gcd(scale, x.denominator)
            return Fraction(det([[int(x * scale) for x in row] for row in matrix]), scale ** len(rows))
        for status, signed_count in by_status.items():
            pred = Fraction(1)
            for k in range(m + 1):
                pred *= rational_det([x for x in status if bin(x).count('1') == k])
            assert pred == Fraction(signed_count, signed_total)
        print(f'  verified the signed law on all {len(by_status)} rank-status patterns', flush=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='+')
    parser.add_argument('--distribution', action='store_true')
    args = parser.parse_args()
    for n in args.orders:
        run(n, args.distribution)
