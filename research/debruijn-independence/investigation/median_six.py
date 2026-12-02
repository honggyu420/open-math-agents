"""A simultaneous extension through six marks of the all-median triple rule."""
from functools import lru_cache

from check_contextual_seven import candidates, children
from check_prime_selector_five_runs import blocks
from median_five import choose as five_baseline, earlier, ordered_from

EARLY_CODES = {(1, 1, 1), (2, 1, 1), (2, 2, 1), (2, 2, 2)}


@lru_cache(maxsize=300000)
def choose(m, s):
    if len(s) <= 3:
        return five_baseline(m, s)
    if len(s) == 4:
        group = blocks(m, s)
        if len(group) == 3:
            return five_baseline(m, s)
        a, b = [x % m for x in group[0][1:3]]
        parts = [divmod(3*((x-a) % m), m) for x in s if x != a]
        code = tuple(i for i, f in sorted(parts, key=lambda v: v[1]))
        return a if code in EARLY_CODES else b
    if len(s) not in (5, 6):
        raise ValueError("the six-layer reference handles one through six marks")
    options = candidates(m, s, [choose(m, f) for f in children(s)])
    if len(options) == 1:
        return options[0]
    a, b = earlier(m, *options)
    if len(s) == 5:
        u = ordered_from(s, a)
        parities = tuple((y-x) % m % 2 for x, y in zip(u, u[1:]+u[:1]))
        if parities == (0, 0, 1, 1, 1):
            return b
    return a
