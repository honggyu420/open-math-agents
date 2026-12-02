"""Universal five-mark selector with mandatory medians and a seven-key four-switch."""
from functools import lru_cache

from check_contextual_seven import candidates, children
from check_four_rigidity import pair_win, triple

EVEN_CODES = {(1, 2, 1), (2, 1, 0), (2, 1, 1), (2, 1, 2), (2, 2, 1)}


def ordered_from(s, x):
    i = s.index(x)
    return s[i:] + s[:i]


def earlier(m, a, b):
    return (a, b) if (b - a) % m % 2 == 0 else (b, a)


@lru_cache(maxsize=200000)
def choose(m, s):
    if len(s) == 1:
        return s[0]
    if len(s) == 2:
        return pair_win(m, *s)
    if len(s) == 3:
        return triple(m, s)[0]
    if len(s) not in (4, 5):
        raise ValueError("the five-layer reference handles one through five marks")
    options = candidates(m, s, [choose(m, f) for f in children(s)])
    if len(options) == 1:
        return options[0]
    a, b = earlier(m, *options)
    if len(s) == 5:
        return a
    u = ordered_from(s, a)
    odd = sum((y - x) % m % 2 for x, y in zip(u, u[1:] + u[:1]))
    if odd == 3:
        offsets = [divmod(3*((x-a) % m), m) for x in u[1:]]
        code = tuple(i for i, _ in sorted(offsets, key=lambda v: v[1]))
        if code == (2, 2, 2):
            return b
        if code in EVEN_CODES:
            v = ordered_from(s, b)
            top = max(range(4), key=lambda k: 5*((v[k]-b) % m)-k*m)
            if top % 2 == 0:
                return b
    return a
