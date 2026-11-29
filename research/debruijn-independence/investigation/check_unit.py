"""Verify the zero/unit-shell construction using integer cyclotomic arithmetic."""
from collections import Counter
from functools import cache
from itertools import product
import sys


def divmod_monic(a, b):
    r = a[:]
    q = [0] * max(0, len(a) - len(b) + 1)
    for i in reversed(range(len(q))):
        q[i] = r[i + len(b) - 1]
        for j, coefficient in enumerate(b):
            r[i+j] -= q[i] * coefficient
    return q, r[:len(b)-1]


@cache
def cyclotomic(m):
    p = [-1] + [0] * (m-1) + [1]
    for d in range(1, m):
        if m % d == 0:
            p, r = divmod_monic(p, cyclotomic(d))
            assert not any(r)
    return p


def rotations(w):
    i = 1
    while w != w[i:] + w[:i]:
        i += 1
    return [w[j:] + w[:j] for j in range(i)]


def check(m):
    modulus = cyclotomic(m)
    def remainder(p):
        return tuple(divmod_monic(p, modulus)[1])
    zero = remainder([0] * m)
    one = remainder([1] + [0] * (m-1))
    roots = {}
    for j in range(m):
        for sign in (-1, 1):
            p = [0] * m
            p[j] = sign
            roots[remainder(p)] = (j, sign)
    seen, shell = set(), []
    for w in product((0, 1), repeat=m):
        if w in seen:
            continue
        rr = rotations(w)
        seen.update(rr)
        h = remainder(list(w))
        if h == zero:
            shell.append((rr, 0))
            continue
        # Check the full unit condition independently of the signed-root lookup.
        norm = [sum(w[i] * w[(i+j) % m] for i in range(m)) for j in range(m)]
        if remainder(norm) == one:
            assert h in roots
            shell.append((rr, 1))
    color = {}
    for rr, unit in shell:
        if unit:
            continue
        common = 1 - rr[0][0]
        for i, w in enumerate(rr):
            c = common if i in (0, 1) else common ^ ((i-1) % 2)
            u = w[1:-1]
            assert u not in color
            color[u] = c
    zero_contexts = set(color)
    for rr, unit in shell:
        if not unit:
            continue
        for w in rr:
            u = w[1:-1]
            if u in zero_contexts:
                continue
            j, sign = roots[remainder(list(w))]
            # phi+j theta in units pi/(2m). Its numerator is odd.
            angle = (2*m-1+2*j*(m-1)+(2*m if sign < 0 else 0)) % (4*m)
            c = angle < 2*m
            assert color.setdefault(u, c) == c
    counts = Counter()
    for rr, unit in shell:
        d = len(rr)
        counts["unit" if unit else "zero"] += 1
        if not unit and 1 < d < m:
            counts["proper nonconstant zero period"] += 1
        contexts = [w[1:-1] for w in rr]
        cc = [color[u] for u in contexts]
        assert sum(cc[i] == cc[(i+1) % d] for i in range(d)) == 1
        assert sum(cc[i] < cc[(i+1) % d] for i in range(d)) == (d-1)//2
        simple_count = 0
        for i, u in enumerate(contexts):
            v = contexts[(i+1) % d]
            a = 1 if len(set(u)) == 1 else color[u]
            b = 0 if len(set(v)) == 1 else color[v]
            # The circular (m-1)-window joining the two successive contexts.
            x = rr[i][1:]
            simple_count += (a < b or len(set(x)) == 1)
        assert simple_count == (1 if d == 1 else (d-1)//2)
    return dict(counts)


if __name__ == "__main__":
    for m in [int(n) for n in sys.argv[1:]] or [5, 7, 9, 11, 15]:
        print(m, check(m), flush=True)
