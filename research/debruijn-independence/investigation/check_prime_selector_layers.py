"""Check the two-layer leader-selection reduction using integer arithmetic."""
import argparse
from itertools import combinations, product
from math import comb

from descent_search import necklaces


def direct(m, marks, forecasts):
    """Forecasts here already include the parity of the observing mark."""
    return {
        a for a in marks
        if all(a == j or (a % 2 ^ (a < j)) == b
               for j, b in zip(marks, forecasts))
    }


def endpoints(m, marks, forecasts):
    extended = (*marks, marks[0] + m)
    bits = (*forecasts, 1 - forecasts[0])
    changes = [i for i in range(len(marks)) if bits[i] != bits[i+1]]
    if len(changes) != 1:
        return set()
    i, = changes
    return {a % m for a in extended[i:i+2] if a % 2 == bits[i]}


def formula(m, marks, forecasts, anchor=None):
    """Check the projected binary and NAE clauses on one fixed assignment."""
    d = (*marks, marks[0] + m)
    t = (*forecasts, 1 - forecasts[0])
    for i in range(len(marks)):
        if d[i] % 2 == d[i+1] % 2 and t[i] != t[i+1] and t[i] != d[i] % 2:
            return False
    if anchor is None:
        return all(not (forecasts[i] == forecasts[l] != forecasts[j])
                   for i, j, l in combinations(range(len(marks)), 3))
    path = forecasts[anchor:] + tuple(1 - x for x in forecasts[:anchor+1])
    return all(x <= y if path[0] == 0 else x >= y for x, y in zip(path, path[1:]))


def check(m):
    if m < 5 or m % 2 == 0:
        raise ValueError("choose an odd circle length at least five")
    rows = masks = 0
    odd_masks = [0] * m
    for mask, period in necklaces(m):
        if not mask:
            continue
        marks = tuple(i for i in range(m) if mask >> i & 1)
        k = len(marks)
        all_odd = all((b-a) % 2 for a, b in zip(marks, (*marks[1:], marks[0]+m)))
        if all_odd:
            odd_masks[k] += 1
        if k == 1:
            continue
        masks += 1
        for t in product((0, 1), repeat=k):
            old, new = direct(m, marks, t), endpoints(m, marks, t)
            assert old == new and len(new) <= 2, (marks, t, old, new)
            assert bool(new) == formula(m, marks, t)
            for anchor in range(k):
                assert bool(new) == formula(m, marks, t, anchor)
            if len(new) == 2:
                first = next(i for i, a in enumerate(marks)
                             if a in new and marks[(i+1) % k] in new
                             and (marks[(i+1) % k] - a) % m % 2 == 0)
                a, b = marks[first], marks[(first+1) % k]
                for j in range(m):
                    if j in marks:
                        continue
                    f, g = (a-j) % m % 2, (b-j) % m % 2
                    assert (f != g) == (0 < (j-a) % m < (b-a) % m)
            rows += 1
    prime = all(m % d for d in range(2, int(m**0.5)+1))
    if prime:
        for k in range(1, m, 2):
            expected = comb((m-k-2)//2, k-1)//k if 3*k <= m else 0
            assert odd_masks[k] == expected
    return masks, rows, sum(odd_masks)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("lengths", type=int, nargs="+")
    for m in p.parse_args().lengths:
        masks, rows, odd = check(m)
        print(f"m={m}, {masks} nonsingleton masks, {rows} forecast rows, {odd} all-odd masks")
