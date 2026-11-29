"""Construct the four-descent independent sets and verify all shifts."""
import argparse
from math import comb
from check_descent_layers import descents, flipped, member


def phase_for_three(word, n, positions):
    a, b, c = positions
    d, e = b-a, c-b
    if d % 2 == 0:
        return 0
    if e % 2 == 0:
        return 1
    return flipped(word, n, a, b, 3) and not flipped(word, n, b, c, 3)


def four_member(word, n):
    marks = descents(word, n)
    if len(marks) < 3:
        return member(word, n, 3, True)
    if len(marks) > 4:
        return False
    if len(marks) == 3:
        return (marks[0] % 2 == 0) ^ phase_for_three(word, n, marks)
    left = phase_for_three(word, n, marks[:3])
    right = phase_for_three(word, n, marks[1:])
    defect = (marks[1]-marks[0]) % 2 ^ left ^ right
    enclosing = n+1-(marks[-1]-marks[0])
    # Move the 00 edge to the first admissible boundary whenever possible.
    first = (enclosing % 2 == 0) ^ left
    early = defect and first
    return (marks[0] % 2 == 0) ^ left ^ early


def check(n):
    if n < 2 or n % 2:
        raise ValueError('choose a positive even order')
    m, h = n+1, n//2
    selected = {w for w in range(1 << n) if four_member(w, n)}
    numerator = h*sum(comb(m, 2*k) for k in range(1, 5)) + 5*comb(m, 10)
    correction = loss = 0
    if m % 3 == 0:
        c = (m//3-1)//2
        correction = 2*c
        loss = (c**3-c)//3
    bound, rem = divmod(6*numerator-m*correction, 6*m)
    assert rem == 0
    for simple in (True, False):
        if not simple:
            selected.symmetric_difference_update((1 << i)-1 for i in range(n+1))
        assert len(selected) == bound+simple-loss
        for w in selected:
            for bit in (0, 1):
                v = (2*w+bit) % (1 << n)
                assert v not in selected or (simple and w == v)
        print(f'n={n} simple={simple} size={len(selected)} upper={bound+simple}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='+', type=int)
    for n in parser.parse_args().orders:
        check(n)
