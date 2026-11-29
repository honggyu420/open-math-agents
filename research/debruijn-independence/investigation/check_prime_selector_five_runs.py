"""Verify the five-block construction and its necklace bounds."""
import argparse
from functools import lru_cache
from itertools import product
from math import prod

from check_prime_selector_three_runs import gaps
from descent_search import necklaces


def blocks(m, marks):
    spacing = gaps(m, marks)
    start = next((i+1) % len(marks) for i, d in enumerate(spacing) if d % 2)
    ordered = list(marks[start:]) + [x+m for x in marks[:start]]
    out = [[ordered[0]]]
    for x in ordered[1:]:
        if (x-out[-1][-1]) % 2:
            out.append([])
        out[-1].append(x)
    return out


@lru_cache(maxsize=None)
def choose(m, marks):
    """Return the leader as a circle site, or None for an omitted shape."""
    runs = blocks(m, marks)
    k = len(runs)
    if k == 1:
        return next(x % m for x in runs[0] if 3*x > 3*runs[0][-1]-2*m)
    if k not in (3, 5):
        return None
    win = max(range(k), key=lambda i: k*runs[i][-1]-i*m)
    a = runs[win]
    if k == 5:
        if not all(good_five(m, tuple(x % m for x in reps)) for reps in product(*runs)):
            return None
        return a[-1] % m
    r = a[-1]
    b = runs[(win+1) % 3][-1] + (m if win+1 >= 3 else 0)
    c = runs[(win+2) % 3][-1] + (m if win+2 >= 3 else 0)
    threshold = max(5*r-2*m, 5*c-4*m)
    b_wins = 5*b-3*m > threshold
    c_blocks = 3*c-2*m > 3*b-m
    return next(x % m for x in a if (b_wins or 5*x > threshold)
                and (not c_blocks or 3*x > 3*c-2*m))


@lru_cache(maxsize=None)
def good_five(m, reps):
    # Sorted cyclic representatives have odd consecutive distances.
    pts = list(reps)
    for i in range(1, 5):
        if pts[i] < pts[i-1]:
            pts[i] += m
    a = max(range(5), key=lambda i: 5*pts[i]-i*m)
    for i, j in enumerate(reps):
        if i == a:
            continue
        cut = tuple(sorted(x for x in reps if x != j))
        lower = choose(m, cut)
        if (reps[a]-j) % m % 2 != (lower-j) % m % 2:
            return False
    return True


@lru_cache(maxsize=None)
def visible(m, marks):
    a = choose(m, marks)
    if a is None:
        return None
    r = (a-1) % m
    if len(marks) > 1:
        b = choose(m, tuple(x for x in marks if x != a))
        assert b is not None
        wanted = 1 - ((b-a) % m % 2)
        if (a-r-1) % m % 2 != wanted:
            r = (a+1) % m
        assert (a-r-1) % m % 2 == wanted
    return (m-1-r-1) % m % 2


def verify(n):
    m = n+1
    if n < 4 or n % 2 or m % 3 == 0 or m % 5 == 0:
        raise ValueError("need even n >= 4, with n+1 coprime to 15")
    full_five = included = boundary = 0
    for mask, period in necklaces(m):
        marks = tuple(i for i in range(m) if mask >> i & 1)
        if not marks:
            continue
        a = choose(m, marks)
        if a is not None:
            assert period == m
            included += 1
            full_five += len(blocks(m, marks)) == 5
            for j in marks:
                if j == a:
                    continue
                lower = choose(m, tuple(x for x in marks if x != j))
                assert lower is not None and (a-j) % m % 2 == (lower-j) % m % 2
            for i in range(m):
                rotated = tuple(sorted((x+i) % m for x in marks))
                assert choose(m, rotated) == (a+i) % m
        if len(marks) == 1:
            continue
        cycle = []
        for i in range(period):
            present = tuple(sorted((x-i-1) % m for x in marks
                                   if x not in (i, (i-1) % m)))
            cycle.append(visible(m, present))
        assert all(x != 1 or y != 1 for x, y in zip(cycle, cycle[1:]+cycle[:1]))
        if a is None:
            if any(x is not None for x in cycle):
                boundary += 1
            assert 2*cycle.count(1) == sum(x is not None for x in cycle)
        else:
            assert None not in cycle and cycle.count(1) == n//2

    # Count linear lifts independently by the free ascent sites and the ends.
    graph_size, simple_size = n+1, n//2+1
    def visit(p, marks):
        nonlocal graph_size, simple_size
        if marks:
            inside = visible(m, marks)
            if inside is not None:
                weight = (marks[0]+1)*(n-1-marks[-1])*prod(
                    b-a-1 for a, b in zip(marks, marks[1:]))
                graph_size += weight
                simple_size += inside*weight
        for j in range(p, n-1):
            visit(j+2, (*marks, j))
    visit(0, ())
    print(f"n={n}, {included} full masks ({full_five} five-block), {boundary} boundary masks, "
          f"{graph_size} vertices, simple maximum {simple_size}, looped maximum {simple_size-1}",
          flush=True)
    visible.cache_clear()
    choose.cache_clear()
    good_five.cache_clear()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("orders", type=int, nargs="+")
    for n in p.parse_args().orders:
        verify(n)
