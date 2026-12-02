"""Check the integer Clifford determinant and a pinned quotient profile polynomial."""

from collections import Counter
from fractions import Fraction
from itertools import combinations


def cycles(action, objects):
    ids, orbits = {}, []
    for item in objects:
        if item in ids:
            continue
        row = []
        x = item
        while x not in ids:
            ids[x] = len(orbits)
            row.append(x)
            x = action(x)
        assert x == item
        orbits.append(row)
    return ids, orbits


def quotient(permutation):
    n = len(permutation)
    def move(x):
        return sum(((x >> i) & 1) << j for i, j in enumerate(permutation))
    directions, direction_orbits = cycles(lambda i: permutation[i], range(n))
    vertex_ids, vertices = cycles(move, range(1 << n))
    parts = [[j for j, orbit in enumerate(vertices) if bin(orbit[0]).count('1') % 2 == p] for p in (0, 1)]
    incoming = [0] * n
    for i, j in combinations(range(n), 2):
        if (incoming[i] >> j) & 1 or (incoming[j] >> i) & 1:
            continue
        a, b = i, j
        while not (incoming[b] >> a) & 1:
            assert not (incoming[a] >> b) & 1
            incoming[b] |= 1 << a
            a, b = permutation[a], permutation[b]
    _, edges = cycles(lambda xi: (move(xi[0]), permutation[xi[1]]),
                      ((x, i) for x in range(1 << n) if bin(x).count('1') % 2 == 0 for i in range(n)))
    indices = [{v: i for i, v in enumerate(side)} for side in parts]
    labeled = []
    for edge in edges:
        x, i = edge[0]
        sign = (-1) ** bin(x & incoming[i]).count('1')
        assert all((-1) ** bin(y & incoming[j]).count('1') == sign for y, j in edge)
        u, v = indices[0][vertex_ids[x]], indices[1][vertex_ids[x ^ (1 << i)]]
        labeled.append((u, v, directions[i], sign * len(edge)))
    periods = [[len(vertices[j]) for j in side] for side in parts]
    return labeled, periods, [len(v) for v in direction_orbits]


def check(permutation, enumerate_profiles=False):
    edges, periods, sizes = quotient(permutation)
    q = len(periods[0])
    weights = list(range(1, len(sizes) + 1))
    form = sum(s * w * w for s, w in zip(sizes, weights))
    by_col = [{} for _ in range(q)]
    for u, v, i, mult in edges:
        by_col[v][u] = by_col[v].get(u, 0) + weights[i] * mult
    prod = Counter()
    for v, row in enumerate(by_col):
        for a, x in row.items():
            for b, y in row.items():
                prod[a, b] += Fraction(x * y, periods[1][v])
    for (a, b), value in prod.items():
        assert value == (form * periods[0][a] if a == b else 0)
    assert all((i, i) in prod for i in range(q))
    if not enumerate_profiles:
        return
    rows = [[] for _ in range(q)]
    for e in edges:
        rows[e[0]].append(e)
    pair_counts = Counter((u, v) for u, v, _, _ in edges)
    pin = next(e for e in edges if pair_counts[e[:2]] == 1)
    all_profiles, pinned_profiles = Counter(), Counter()
    def visit(u, cols, counts, signed_weight, pinned):
        if u == q:
            all_profiles[tuple(counts)] += signed_weight
            if pinned:
                pinned_profiles[tuple(counts)] += signed_weight
            return
        for e in rows[u]:
            _, v, orbit, scale = e
            if v in cols:
                continue
            flips = sum(a > v for a in cols)
            counts[orbit] += 1
            visit(u + 1, cols | {v}, counts, signed_weight * scale * (-1) ** flips, pinned or e == pin)
            counts[orbit] -= 1
    visit(0, set(), [0] * len(sizes), 1, False)
    constant = 1
    for p in periods[0]:
        constant *= p
    def polynomial(degree):
        terms = Counter({(0,) * len(sizes): 1})
        for _ in range(degree):
            after = Counter()
            for signature, coefficient in terms.items():
                for i, s in enumerate(sizes):
                    key = list(signature)
                    key[i] += 2
                    after[tuple(key)] += coefficient * s
            terms = after
        return terms
    wanted = polynomial(q // 2)
    sign = 1 if sum(all_profiles.values()) > 0 else -1
    assert {k: v for k, v in all_profiles.items() if v} == {k: sign * constant * v for k, v in wanted.items()}
    pu, pv, pi, multiplier = pin
    adjusted = {}
    for signature, coefficient in polynomial(q // 2 - 1).items():
        shifted = list(signature)
        shifted[pi] += 2
        adjusted[tuple(shifted)] = Fraction(constant * multiplier ** 2 * coefficient, periods[0][pu] * periods[1][pv])
    assert {k: abs(v) for k, v in pinned_profiles.items() if v} == adjusted
    print(f's={len(permutation)}, directions={sizes}, q={q}, signed profiles={len(wanted)}, pinned={len(adjusted)}')


if __name__ == '__main__':
    for s in (3, 5, 7, 9, 11):
        check(tuple(range(1, s)) + (0,), s <= 7)
    check((1, 2, 0, 3, 4), True)
    check((1, 2, 0, 4, 5, 3, 6))
