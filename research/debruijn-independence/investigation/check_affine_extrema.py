"""Check the reciprocal triple obstruction to independently chosen quintuple extrema."""

import argparse
from collections import Counter
from itertools import product
from check_affine_crossings import coordinates, necklaces, rotations, scores


def canonical(g):
    return min(rotations(g))


def feasible(m, classes, free_triples):
    choices = []
    for g in sorted(set(canonical(g) for g in classes)):
        values = scores(m, coordinates(g))
        leaders = range(3) if free_triples and len(g) == 3 else {
            values.index(min(values)), values.index(max(values))
        }
        choices.append([{u for i, u in enumerate(rotations(g)) if (t-i) % len(g) % 2}
                        for t in leaders])
    for selected in product(*choices):
        active = set().union(*selected)
        for g in active:
            e = g[0] + g[-1]
            if any((*g[1:-1], a, e-a) in active for a in range(3, e-2, 2)):
                break
            if (*g[1:-2], g[0] + g[-2] + g[-1]) in active:
                break
        else:
            return True
    return False


def classes(m, w, x, y, z):
    t, s = w + x + y, x + y + z
    b = m - t - s
    return (x, y, z, b, t), (w, x, y, s, b), (b, t, s)


def contract(u):
    return (*u[1:-2], u[-2] + u[-1] + u[0])


def check(m):
    if m < 5 or any(m % d == 0 for d in range(2, int(m**0.5) + 1)):
        raise ValueError("expected prime circumference at least five")
    if m < 23:
        assert feasible(m, necklaces(m), False)
        return 0, 0
    valid = 0
    multiplicity = Counter()
    small = range(3, (m + 4) // 5, 2)
    for w, x, y, z in product(small, repeat=4):
        B, D, C = classes(m, w, x, y, z)
        if 5 * min(C) <= m:
            continue
        valid += 1
        reverse_B, reverse_D, reverse_C = classes(m, z, x, y, w)
        assert C == (reverse_C[0], reverse_C[2], reverse_C[1])
        for quint in (B, D, reverse_B, reverse_D):
            values = scores(m, coordinates(quint))
            assert values.index(min(values)) == 3 and values.index(max(values)) == 0
        assert contract(rotations(B)[2]) == C
        assert contract(rotations(D)[2]) == rotations(C)[2]
        a = rotations(C)[1]
        b = rotations(reverse_C)[1]
        assert a[1:-1] == b[:-2] and a[0] + a[-1] == b[-2] + b[-1]
        if m <= 47:
            assert not feasible(m, (B, D, C, reverse_B, reverse_D, reverse_C), True)
        multiplicity.update({canonical(g) for g in (B, D, reverse_B, reverse_D)})
    assert valid > 0 and max(multiplicity.values()) <= 4
    return valid, (valid + 3) // 4


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="+")
    for prime in parser.parse_args().prime:
        print(prime, *check(prime), flush=True)
