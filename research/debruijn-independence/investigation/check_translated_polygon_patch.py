"""Exact affine-arrangement certificate for the translated-polygon patch."""

from fractions import Fraction as Q


def comparisons(t, U, j, A):
    s = t + j
    h = 2*A - 1
    tests = [s, s*s-U-t*t]
    for eta in (-1,1):
        X = -(U+t*t/2) + s*s/2 - Q(h, 2) + eta*s
        Y = -s + eta*h
        G = (Y*Y-t*t)/2
        tests.extend((X+G, -X+G, Y))
    return tests


def acceptable(values):
    s, D, *remaining = values
    neighbors = []
    for left, right, Y in (remaining[:3], remaining[3:]):
        assert not (left<0 and right<0)
        if left < 0:
            neighbors.append((0,0))
        elif right < 0:
            neighbors.append((1,1))
        else:
            neighbors.append((int(Y>0),int(Y<0)))
    needed = [D<0 or s>0,D<0 or s<0]
    return all(not need or neighbors[0][p]!=neighbors[1][p]
               for p,need in enumerate(needed))


def check(band):
    triangle = [(Q(0), Q(0)), (Q(1,2), Q(0)), (Q(0), Q(1))]
    triangle = [(t,U+band) for t,U in triangle]
    for j in range(-14,15):
        for A in (-1,1):
            vertices = [comparisons(t,U,j,A) for t,U in triangle]
            interior = []
            for signs in zip(*vertices):
                # Each test is affine. The weak signs at the vertices
                # agree and at least one is strict, so every interior point
                # has the strict sign of their sum.
                assert min(signs) >= 0 or max(signs) <= 0
                assert any(signs)
                interior.append(sum(signs))
            if band == 0:
                expected = j != 0 or A == -1
            else:
                expected = abs(j)>2 or A == (1 if abs(j)==2 else -1)
            assert acceptable(interior) == expected
    print(f'band {band}: 29 offsets and both letters verified at three vertices')


if __name__ == '__main__':
    check(0)
    check(2)
