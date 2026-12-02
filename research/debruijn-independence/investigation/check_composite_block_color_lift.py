"""Exact order-26 replay of the divisor-recursive block-color lift."""
from functools import lru_cache
from gzip import decompress
from itertools import combinations, product
from pathlib import Path

from check_prime_block_color_lift import index
from check_primitive_decoration_obstruction import period, rotate
from check_typical_repeated_neighborhoods import lifts
from debruijn_odd import sine_weights


@lru_cache(None)
def binary_cut(q):
    root = Path(__file__).resolve().parents[1]
    data = decompress((root / 'certificates' / f'fixed-axis-{q-1}.colors.gz').read_bytes())
    table = [(data[i//8] >> (i%8)) & 1 for i in range(2**(q-2))]
    for bits in product((0,1), repeat=q):
        colors = [table[index(rotate(bits,j)[1:-1])] for j in range(q)]
        assert sum(b == colors[(j+1)%q] for j,b in enumerate(colors)) == q//period(bits)
    return table


@lru_cache(None)
def weights(q, p):
    return sine_weights(q, 2**(p-1))


def complete_primary(known, q, p):
    # Remainder of sum(k>0) a_k*x**k modulo the qth cyclotomic polynomial.
    poly = {3: (1,1,1), 9: (1,0,0,1,0,0,1)}[q]
    rem = [0]+list(known)
    for top in range(q-1, len(poly)-2, -1):
        coef = rem[top]
        for i, a in enumerate(poly):
            rem[top-len(poly)+1+i] -= coef*a
    if any(rem[1:]) or not 0 <= -rem[0] < 2**(p-1):
        return None
    return (-rem[0],)+tuple(known)


@lru_cache(None)
def lifted(context, p):
    q = len(context)+1
    a = tuple(x//2 for x in context)
    ws, tol = weights(q, p)
    score = sum(x*y for x,y in zip(a,ws))
    if abs(score) > tol:
        return int(score > 0)
    primary = complete_primary(a, q, p)
    if primary is None:
        return 0
    t = period(primary)
    if t == 1:
        return binary_cut(q)[index(x%2 for x in context[:-1])]
    start = min(range(t), key=lambda j: rotate(primary,j))
    offset = (-start) % t
    if t == q:
        return offset % 2
    # The two blocked beta values are arbitrary because the smaller context
    # omits its own package and the last bit of its immediately prior package.
    beta = (0,) + tuple(x%2 for x in context[:-1]) + (0,)
    ordered = rotate(beta, -offset)
    packages = tuple(index(ordered[j:j+t]) for j in range(0,q,t))
    return lifted(packages[1:], t) ^ (offset%2)


def check():
    p, q, m = 3, 9, 27
    target = set(range(p-1,m,p))
    assigned = {}
    necklaces = 0
    for size in (0,1,2):
        for changed in combinations(range(m), size):
            for circle in lifts(m, target.symmetric_difference(changed)):
                if circle != min(rotate(circle,p*j) for j in range(q)):
                    continue
                necklaces += 1
                seq = tuple(int(circle[j:j+p], 2) for j in range(0,m,p))
                e = period(seq)
                assert period(circle) == p*e
                colors = [lifted(rotate(seq,j)[1:],p) for j in range(q)]
                assert sum(c == colors[(j+1)%e] for j,c in enumerate(colors[:e])) == 1
                for j in range(e):
                    context = rotate(seq,j)[1:]
                    assert lifted(context[:-1]+(context[-1]^1,),p) == colors[j]
                values = [colors[i//p] ^ (i%p%2) for i in range(p*e)]
                for j in range(e):
                    if colors[j] == colors[(j+1)%e] == 1:
                        values[(j+1)*p-1] = 0
                assert sum(values) == (p*e-1)//2
                for i, b in enumerate(values):
                    word = int(rotate(circle,i)[1:],2)
                    assert assigned.setdefault(word,b) == b
    chosen = {word for word,b in assigned.items() if b}
    for word in chosen:
        head = (2*word) & (2**(m-1)-1)
        assert not {head,head+1} & chosen
    # Force the intermediate t=3, q/t=3 branch and vary the beta package period.
    primary = (0,1,2)*3
    for beta in product((0,1), repeat=q):
        seq = tuple(2*a+b for a,b in zip(primary,beta))
        e = period(seq)
        colors = [lifted(rotate(seq,j)[1:],p) for j in range(e)]
        assert sum(c == colors[(j+1)%e] for j,c in enumerate(colors)) == 1
    print(f'p=3, q=9: all {necklaces} touched necklaces sharp; '
          f'{len(chosen)} selected out of {len(assigned)} windows. '
          'Checked 512 extra recursive t=3 examples.')


if __name__ == '__main__':
    check()
