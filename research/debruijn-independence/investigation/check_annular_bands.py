"""Enumerate and repair the annular bands of annular-bands.md (moderate odd m)."""
import argparse
import cmath
import math
from collections import Counter
from itertools import product

from check_unit import cyclotomic, divmod_monic, rotations


def run(m):
    if m < 7 or m % 2 == 0:
        raise ValueError('use odd m >= 7')
    phi = cyclotomic(m)
    delta = math.pi / m
    eps, b = math.sin(delta / 2), math.cos(delta / 2)
    theta = math.pi - delta
    weights = [cmath.exp(1j * ((math.pi + theta) / 2 + j * theta)) for j in range(m)]
    seen, circles, colors = set(), [], {}
    band_counts = Counter()

    def iszero(p):
        return not any(divmod_monic(p, phi)[1])

    def sign(v, midpoint):
        p = [1, *(2 * bit for bit in v[1:-1]), 1] if midpoint else v
        value = sum(w.imag * bit for w, bit in zip(weights, p))
        if abs(value) < 1e-8:
            if not iszero([p[j] + p[-j-1] for j in range(m)]):
                raise ValueError('increase precision for the near-zero imaginary part')
            return 1
        return int(value > 0)

    def in_band(s, norm):
        def cmp(value, poly):
            if abs(value) > 1e-7:
                return 1 if value > 0 else -1
            if iszero(poly):
                return 0
            raise ValueError('increase precision for the near-boundary radius')

        lower = [49*(2*norm[j]-norm[j-1]-norm[(j+1)%m])-64*(j==0) for j in range(m)]
        upper = [49*norm[j]-36*(j==0) for j in range(m)]
        if cmp(4*49*b*b*s-64, lower) <= 0 or cmp(49*s-36, upper) >= 0:
            return False
        # Include lower stripe endpoints and exclude upper ones. Inspect both
        # neighboring stripes in case a rounded quotient is an integer.
        k = int(7*s/(32*eps*eps))
        def endpoint(u):
            p = [28*norm[j]-u*(2*(j==0)+(j==1)+(j==m-1)) for j in range(m)]
            return cmp(28*s-4*u*eps*eps, p)
        return any(endpoint(32*t) >= 0 and endpoint(32*t+4) < 0 for t in range(max(0,k-1),k+2))

    for word in product((0, 1), repeat=m):
        if word in seen:
            continue
        rr = rotations(word)
        seen.update(rr)
        s = abs(sum(w*bit for w, bit in zip(weights, word)))**2
        norm = [sum(word[i]*word[(i+j)%m] for i in range(m)) for j in range(m)]
        if s < 1e-12:
            if not iszero(list(word)):
                raise ValueError('unresolved zero amplitude')
            s = 0
            for j, v in enumerate(rr):
                pin = 1-word[0] if j < 2 else (1-word[0]) ^ ((j-1)%2)
                colors[v[1:-1]] = pin
        if abs(s-1) < 1e-8:
            if not iszero([v-(i==0) for i,v in enumerate(norm)]):
                raise ValueError('unresolved unit radius')
            s = 1
        target = in_band(s, norm)
        us = [v[1:-1] for v in rr]
        if target:
            band_counts.update(us)
        circles.append((rr, us, s, target))

    def rises(us):
        return sum(colors[u] < colors[us[(j+1)%len(us)]] for j,u in enumerate(us))

    for rr, us, _, _ in circles:
        for u,v in zip(us,rr):
            if u not in colors:
                colors[u] = sign(v, True)
    old = colors.copy()
    profitable, remaining = [], []
    def in_rectangle(context):
        # Orient by complementation so the tested context has old color zero.
        u = tuple(1-bit for bit in context) if old[context] else context
        if u[0] != 1 or u[-1] != 1:
            return False
        z = 1j*eps + sum(weights[j+1]*bit for j, bit in enumerate(u))
        return -.75 < z.real < -2/3 and -1/3 < z.imag/eps < -1/6
    for rr, us, _, target in circles:
        if not target or rises(us) == (len(us)-1)//2:
            continue
        good = [u for u,v in zip(us,rr) if band_counts[u]==1 and sign(v,False)!=colors[u]]
        if not good:
            raise ValueError('missing private repair context')
        preferred = [u for u in good if in_rectangle(u)]
        if preferred:
            profitable.append(min(preferred))
        else:
            remaining.append(min(good))
    switches = profitable + remaining
    for u in switches:
        colors[u] ^= 1

    def totals(raw, simple):
        result = 0
        for x in product((0,1),repeat=m-1):
            u,v = x[:-1],x[1:]
            tail = 1 if simple and len(set(u))==1 else raw[u]
            head = 0 if simple and len(set(v))==1 else raw[v]
            result += tail < head or (simple and len(set(x))==1)
        return result
    for rr, us, s, target in circles:
        if target or s == 0 or s >= 1:
            if rises(us) != (len(us)-1)//2:
                raise ValueError('failed protected ordinary necklace')
            contribution = sum((1 if len(set(u))==1 else colors[u]) <
                               (0 if len(set(us[(j+1)%len(us)]))==1 else colors[us[(j+1)%len(us)]])
                               or len(set(rr[j][1:]))==1 for j,u in enumerate(us))
            if contribution != (1 if len(us)==1 else (len(us)-1)//2):
                raise ValueError('failed protected split-constant necklace')
    gains = [totals(colors,simple)-totals(old,simple) for simple in (False,True)]
    if min(gains)<0:
        raise ValueError('the cut decreased')
    return sum(target for _,_,_,target in circles), len(switches), len(profitable), gains


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lengths',nargs='+',type=int)
    for m in parser.parse_args().lengths:
        print(m, run(m), flush=True)
