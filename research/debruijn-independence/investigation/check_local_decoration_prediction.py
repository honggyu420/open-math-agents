"""Exact local-predictor tests on the equal-gap primitive-sibling interface."""
from itertools import product
from math import sqrt

from check_primitive_decoration_obstruction import period, rotate


def prepare(q, offsets, p=3):
    rows = []
    for decoration in product(range(1, p), repeat=q):
        if decoration != min(rotate(decoration, j) for j in range(q)):
            continue
        e = period(decoration)
        features = []
        for j in range(e):
            if decoration[j] == 1:
                features.append(None)
                continue
            index = 0
            for s in offsets:
                index = (p-1)*index + decoration[(j+s) % e]-1
            features.append(index)
        rows.append((e, features))
    return rows


def check(q, offsets, p=3):
    a = p-1
    rows = prepare(q, offsets, p)
    active = sorted({j for _, xs in rows for j in xs if j is not None})
    rank = {key: j for j, key in enumerate(active)}
    max_advantage = 0
    for pred in product((-1, 1), repeat=len(active)):
        total = 0
        pairs = [0] * q
        positions = [0] * q
        min_local_errors = 0
        qualified = plus = 0
        for e, xs in rows:
            ys = [0 if key is None else pred[rank[key]] for key in xs]
            eligible = sum(bool(y) for y in ys)
            qualified += eligible
            plus += ys.count(1)
            # Allow the sharp phase to vary arbitrarily with the entire
            # necklace. This relaxes every binary cross-necklace constraint.
            net = max(sum(v * (2*((p*j-h)%(p*e)%2)-1) for j, v in enumerate(ys))
                      for h in range(p*e))
            total += net
            min_local_errors += (eligible-net)//2
            for t in range(1, q, 2):
                pairs[t] += sum(v != 0 and v == ys[(j+t)%e] for j, v in enumerate(ys))
                positions[t] += e
        assert qualified == (p-2)*a**(q-1)
        K = len({(i-j)%q for i in offsets for j in offsets})
        assert total <= a**q * (6*sqrt(K/q)+1/q) + 2*a**(q/3)
        for t in range(1, q, 2):
            if set(offsets) & {(j+t)%q for j in offsets}:
                continue
            assert positions[t] == a**q
            # Verify the independent-sample count by exact integer arithmetic.
            assert pairs[t]*a**q == plus**2+(qualified-plus)**2
            assert 2*min_local_errors >= pairs[t]-t*len(rows)
        max_advantage = max(max_advantage, total)
    print(f'p={p}, q={q}, S={offsets}: {2**len(active)} local predictors; '
          f'best relaxed sharp accuracy {(qualified+max_advantage)/(2*qualified):.5f}.')


if __name__ == '__main__':
    for args in [(5, (0,)), (7, (0,1)), (9, (8,0,1)), (11, (0,2)), (5, (0,), 5)]:
        check(*args)
