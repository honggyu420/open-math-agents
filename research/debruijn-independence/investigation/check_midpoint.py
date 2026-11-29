"""Test the midpoint construction on every necklace; classify its failures."""
import cmath
import math
from collections import Counter
from itertools import product
import sys
from check_unit import cyclotomic, divmod_monic, rotations


def check(m):
    phi = cyclotomic(m)
    theta = math.pi * (1 - 1/m)
    weights = [cmath.exp(1j * ((math.pi+theta)/2 + j*theta)) for j in range(m)]
    eps = math.sin(math.pi/(2*m))
    zero_colors, seen, necklaces = {}, set(), []
    def iszero(p):
        return not any(divmod_monic(p, phi)[1])
    def sign(u):
        score = eps + sum(weights[j+1].imag * b for j, b in enumerate(u))
        if abs(score) < 1e-8:
            p = [1] + [2*v for v in u] + [1]
            # Im(exp(i phi) P)=0 iff P + zeta^(-1) conjugate(P)=0.
            assert iszero([p[j]+p[-j-1] for j in range(m)])
            return 1
        return int(score > 0)
    for w in product((0, 1), repeat=m):
        if w in seen:
            continue
        rr = rotations(w)
        seen.update(rr)
        r = abs(sum(a*b for a, b in zip(w,weights)))
        if r < 1e-8:
            assert iszero(list(w))
            r = 0
            common = 1-w[0]
            for i, v in enumerate(rr):
                u = v[1:-1]
                assert u not in zero_colors
                zero_colors[u] = common if i < 2 else common ^ ((i-1) % 2)
        if abs(r-1) < 1e-8:
            norm = [sum(w[i]*w[(i+j)%m] for i in range(m)) for j in range(m)]
            norm[0] -= 1
            assert iszero(norm)
            r = 1
        necklaces.append((rr,r))
    cache = dict(zero_colors)
    counts = Counter()
    for rr, r in necklaces:
        d = len(rr)
        us = [w[1:-1] for w in rr]
        for u in us:
            if u not in cache:
                cache[u] = sign(u)
        c = [cache[u] for u in us]
        loops = sum(c[i]<c[(i+1)%d] for i in range(d))
        simple = 0
        for i, u in enumerate(us):
            v = us[(i+1)%d]
            a,b = (1 if len(set(u)) == 1 else cache[u]), (0 if len(set(v)) == 1 else cache[v])
            simple += (a<b or len(set(rr[i][1:])) == 1)
        if r == 0 or r >= 1:
            assert loops == (d-1)//2
            assert simple == (1 if d==1 else (d-1)//2)
            counts["sharp claimed necklaces"] += 1
        else:
            counts["annular necklaces"] += 1
            counts["looped failures"] += loops != (d-1)//2
            counts["simple failures"] += simple != (d-1)//2
            if r > 1/(2*math.cos(math.pi/(2*m))) + 1e-8:
                triple = any(w[0] == w[1] == w[2] for w in rr)
                if not triple:
                    assert loops == simple == (d-1)//2
                    counts["extra annular class"] += 1
    return dict(counts)


if __name__ == "__main__":
    for m in map(int,sys.argv[1:]):
        print(m,check(m),flush=True)
