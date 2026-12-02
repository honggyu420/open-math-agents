"""Check an exact minimum number of flips needed to sharpen an order-32 circle."""
from collections import defaultdict
from functools import lru_cache
import gzip
import json
from pathlib import Path

from check_forest_boundary_cores import incident, windows
from check_forest_order32_delta import N, MASK, prior_membership

HERE = Path(__file__).resolve().parent


@lru_cache(None)
def traces(period, minimum):
    """Enumerate all independent traces of the required cardinality or greater."""
    result = []

    def visit(i, value, count):
        if count + (period - i + 1) // 2 < minimum:
            return
        if i == period:
            if period == 1 or not (value & 1 and (value >> (period - 1)) & 1):
                result.append(value)
            return
        visit(i + 1, value, count)
        if i == 0 or not ((value >> (i - 1)) & 1):
            visit(i + 1, value | (1 << i), count + 1)

    visit(0, 0, 0)
    return result


def lower_bound(target, prices, before):
    circles = sorted(incident(prices) | {target})
    locations = defaultdict(list)
    data = {}
    for circle in circles:
        words = windows(circle)
        baseline = sum(int(before(w, False)) << i for i, w in enumerate(words))
        minimum = len(words) // 2 if circle == target else bin(baseline).count("1")
        data[circle] = (words, baseline, minimum)
        for w in words:
            locations[w].append(circle)
    assert all(len(locations[w]) == 2 for w in prices)

    certificate_bound = 0
    for circle, (words, baseline, minimum) in data.items():
        costs = []
        for w in words:
            price = prices.get(w, 0)
            costs.append(1 - price if locations[w][0] == circle else price)
        values = []
        for trace in traces(len(words), minimum):
            delta = trace ^ baseline
            cost = 0
            while delta:
                low = delta & -delta
                cost += costs[low.bit_length() - 1]
                delta -= low
            values.append(cost)
        certificate_bound += min(values)
    return certificate_bound, len(circles)


def verify():
    src = json.loads(gzip.decompress((HERE / "forest-order32-exact-support.json.gz").read_bytes()))
    target, raw, repair = src["target"], src["prices"], src["repair"]
    prices = {int(w): cost for w, cost in raw.items()}
    assert all(0 <= w <= MASK and isinstance(v, int) for w, v in prices.items())
    before = prior_membership()
    bound, circles = lower_bound(target, prices, before)
    flips = set(repair)
    assert len(flips) == len(repair) and all(0 <= w <= MASK for w in flips)
    after = lambda w: before(w, False) ^ (w in flips)
    for w in flips:
        if after(w):
            left, right = (2*w) & MASK, w // 2
            for z in (left, left + 1, right, right + (1 << (N-1))):
                assert z == w or not after(z)
    for c in incident(flips) | {target}:
        words = windows(c)
        assert sum(map(after, words)) >= sum(before(w, False) for w in words)
    center = windows(target)
    assert sum(map(after, center)) == len(center) // 2
    assert len(flips) == bound
    added = sum(map(after, flips))
    print(f'{len(prices)} integer prices on {circles} circles give a lower bound of {bound}.')
    print(f'A global repair adds {added} words and removes {bound-added}, attaining {bound} changes.')


if __name__ == "__main__":
    verify()
