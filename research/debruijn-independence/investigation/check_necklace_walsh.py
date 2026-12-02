"""Check the exact necklace trace and the least-squares solutions using integers."""
from fractions import Fraction
from functools import reduce
from math import comb, gcd
from pathlib import Path


def walsh(xs):
    out = list(xs)
    stride = 1
    while stride < len(out):
        for start in range(0, len(out), 2*stride):
            for j in range(start, start+stride):
                a, b = out[j], out[j+stride]
                out[j], out[j+stride] = a+b, a-b
        stride *= 2
    return out


def count(x):
    return bin(x).count('1')


def rotate(x, m):
    return (x >> 1) | ((x & 1) << (m-1))


def trace(values, x, m):
    total = 0
    for _ in range(m):
        total += values[x >> 1]
        x = rotate(x, m)
    return total


def stabilizer(x, m):
    start = x
    for p in range(1,m+1):
        x = rotate(x, m)
        if x == start:
            return m//p


def divisor_coefficients(m):
    orders = []
    for d in range(1,m+1):
        if m % d == 0:
            mult = sum(gcd(j,m) == d for j in range(m))
            masks = [sum(1 << j for j in range(i,m,d)) for i in range(d)]
            orders.append((mult << d, masks))
    return [sum(w for w, blocks in orders if all(count(a & b)%2==0 for b in blocks))
            for a in range(1 << m)]


def least(m, spectrum):
    n = m-1
    scale = reduce(lambda a,b:a*b//gcd(a,b), range(1,m+1))
    denominator = (1 << m)*scale
    coeff = [spectrum[a]*scale//(m-count(a)) for a in range(1 << n)]
    values = walsh(coeff)
    assert all(trace(values,x,m) == denominator*stabilizer(x,m) for x in range(1 << m))
    prime = all(m % j for j in range(2,m))
    if prime:
        for w, value in enumerate(values):
            k = count(w)
            assert Fraction(value,denominator) == (1+Fraction(n*(-1)**k,comb(n,k)))/m
    else:
        assert min(values[1 << j] for j in range(n)) < 0
    print(f'm={m}, minimum matching marginal {Fraction(min(values),denominator)}')


def context_check(m, spectrum, simple):
    n = m-1
    size = 1 << n
    root = Path(__file__).resolve().parents[1] / 'certificates'
    bits = (root / f'binary-{n}-reflected.bits').read_bytes()
    selected = {w for w in range(size) if bits[w//8] >> (w%8) & 1}
    if not simple:
        for backwards in (False,True):
            rail = {((1 << k)-1) << (n-k if backwards else 0) for k in range(n+1)}
            candidate = selected ^ rail
            if all((2*w+b)%size not in candidate for w in candidate for b in (0,1)):
                selected = candidate
                break
        else:
            raise AssertionError('straight transfer failed')
    mask = size//2-1
    colors = [None]*(mask+1)
    if simple:
        colors[0] = colors[mask] = 0
    for w in selected:
        if simple and w in (0,size-1):
            continue
        for a, c in ((w >> 1,0),(w & mask,1)):
            assert colors[a] in (None,c)
            colors[a] = c
    colors = [x or 0 for x in colors]
    equal = [int(colors[w >> 1]==colors[w & mask]) for w in range(size)]
    physical = [trace(equal,x,m) for x in range(1 << m)]
    actual = walsh(physical)
    for a in range(1,1 << m):
        target = spectrum[a]
        if simple and count(a)%2==0:
            target += 4*(m-2*count(a))
        assert actual[a] == target
    assert walsh(equal)[-1] != 0


if __name__ == '__main__':
    for m in (5,7,9,11,13,15):
        spec = divisor_coefficients(m)
        least(m,spec)
        for simple in (True,False):
            context_check(m,spec,simple)
