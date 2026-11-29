"""Verify the all-order five-gap identity or test the resulting induced-graph sets."""
import argparse
from itertools import combinations, product
from math import comb
from check_descent_layers import descents, flipped, member
from check_four_descent_layers import phase_for_three


def fourth_phase(parities, thirds, fifths, upper_sum):
    p, q, r = parities
    a, b, c = thirds
    left = p and (not q or (a and not b))
    right = q and (not r or (b and not c))
    defect = p ^ left ^ right
    if not defect:
        return left
    if not (p ^ q ^ r):
        return False
    u, v, w = fifths
    return (not p) or (w and (u or not v)) or (u and upper_sum)


def audit_five():
    # All relevant signs are invariant under cyclic rotation. Each type below
    # is represented with a smallest gap first. The prefix-fraction reduction
    # in the proof makes this integer grid exhaustive even on equality faces.
    observed = set()
    for cuts in combinations(range(1, 75), 4):
        starts = (0,) + cuts
        lengths = tuple(b-a for a, b in zip(starts, cuts+(75,)))
        if lengths[0] != min(lengths) or all(x == 15 for x in lengths):
            continue
        ring = lengths+lengths
        categories = tuple((x > 25)-(x < 25) for x in lengths)
        fifths = tuple(x > 15 for x in lengths)
        totals = tuple(sum(ring[i:i+3]) >= 45 for i in range(5))
        observed.add((categories, fifths, totals))
    tested = 0
    for categories, fifths, totals in observed:
        for parity in product((False, True), repeat=5):
            if sum(parity) % 2 == 0:
                continue
            ties = [i for i in range(5) if parity[i] and categories[i] == 0]
            for choices in product((False, True), repeat=len(ties)):
                thirds = [p and c > 0 for p, c in zip(parity, categories)]
                for i, choice in zip(ties, choices):
                    thirds[i] = choice
                pp = parity+parity
                tt = thirds+thirds
                ff = fifths+fifths
                phases = [fourth_phase(pp[i:i+3], tt[i:i+3], ff[i:i+3], totals[i]) for i in range(5)]
                bad = [i for i in range(5) if parity[i] ^ phases[i] ^ phases[(i+1) % 5]]
                assert len(bad) == 1
                j = bad[0]
                assert parity[j-1] or not phases[j]
                tested += 1
    print(f'non-equilateral cyclic sign types={len(observed)}, parity and decoration checks={tested}')


def four_linear_phase(word, n, positions):
    m = n+1
    gaps = [b-a for a, b in zip(positions, positions[1:])]
    third_bits = [flipped(word, n, a, b, 3) for a, b in zip(positions, positions[1:])]
    return fourth_phase([x % 2 for x in gaps], third_bits,
                        [5*x > m for x in gaps], 5*sum(gaps) >= 3*m)


def selected(word, n):
    marks = descents(word, n)
    k = len(marks)
    if k < 3:
        return member(word, n, 3, True)
    if k == 3:
        bit = phase_for_three(word, n, marks)
    elif k == 4:
        bit = four_linear_phase(word, n, marks)
    elif k == 5:
        left = four_linear_phase(word, n, marks[:-1])
        right = four_linear_phase(word, n, marks[1:])
        enclosing = n+1-marks[-1]+marks[0]
        defect = (marks[1]-marks[0]) % 2 ^ left ^ right
        early = defect and ((enclosing % 2 == 0) ^ left)
        bit = left ^ early
    else:
        return False
    return (marks[0] % 2 == 0) ^ bit


def check(n):
    if n < 2 or n % 2:
        raise ValueError('choose a positive even order')
    h, m = n//2, n+1
    chosen = {w for w in range(1 << n) if selected(w, n)}
    numerator = h*sum(comb(m, 2*k) for k in range(1, 6)) + 6*comb(m, 12)
    correction = loss = 0
    if m % 3 == 0:
        c = (m//3-1)//2
        correction += 5*c
        loss += (c**3-c)//3
    if m % 5 == 0:
        a = m//5-1
        correction += 3*a
        loss += (a**5-a)//5
    bound, rem = divmod(15*numerator-m*correction, 15*m)
    assert rem == 0
    for simple in (True, False):
        if not simple:
            chosen.symmetric_difference_update((1 << i)-1 for i in range(n+1))
        assert len(chosen) == bound+simple-loss
        for word in chosen:
            for bit in (0, 1):
                other = (2*word+bit) % (1 << n)
                assert other not in chosen or (simple and word == other)
        print(f'n={n} simple={simple} size={len(chosen)} upper={bound+simple}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audit', action='store_true')
    parser.add_argument('orders', nargs='*', type=int)
    args = parser.parse_args()
    if args.audit:
        audit_five()
    for n in args.orders:
        check(n)
