"""Verify the rational-chamber certificate for all pure five-odd-gap circles."""
import argparse
import json
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from check_prime_selector_five_runs import blocks

TABLE = {tuple(k):tuple(v) for k, v in json.loads(
    Path(__file__).with_name("prime-selector-five-table.json").read_text())}


def choose_three(m, runs):
    """Return an unwrapped selected point of three increasing blocks."""
    w = max(range(3), key=lambda i: 3*runs[i][-1]-i*m)
    r = runs[w][-1]
    b = runs[(w+1) % 3][-1] + m*((w+1)//3) - r
    c = runs[(w+2) % 3][-1] + m*((w+2)//3) - r
    bi, bf = divmod(15*b, m)
    ci, cf = divmod(15*c, m)
    cutoff = TABLE.get((bi, ci, int(bf < cf)), (16, 0))
    for x in runs[w][:-1]:
        if 3*c-2*m > 3*b-m and 3*(x-r) <= 3*c-2*m:
            continue
        yi, yf = divmod(15*(m+x-r), m)
        if (yi, int(bf < yf)+int(cf < yf)) >= cutoff:
            return x
    return r


def pure_winners(m, D):
    """Use indices as parity data, independent of geometric coordinate parity."""
    lower_choices = []
    for j in range(5):
        inds = [(j+i) % 5 for i in (-1, 1, 2, 3)]
        xs = [D[(j+i) % 5] + ((j+i)//5)*m for i in (-1, 1, 2, 3)]
        b = choose_three(m, [xs[:2], xs[2:3], xs[3:]])
        lower_choices.append(inds[xs.index(b)])
    return [a for a in range(5) if all(j == a or (a-j) % 5 % 2 == (b-j) % 5 % 2
                                        for j,b in enumerate(lower_choices))]


@lru_cache(maxsize=None)
def grid_winner(D):
    winners = pure_winners(75, D)
    assert len(winners) == 1, (D,winners)
    return winners[0]


def classify(m, D):
    # Subtract the first mark. The four nonzero fractional parts are distinct.
    scaled = [divmod(15*(x-D[0]), m) for x in D[1:]]
    fractions = sorted(f for _,f in scaled)
    assert len(set(fractions)) == 4 and fractions[0] > 0
    grid = (0, *(5*z+1+fractions.index(f) for z,f in scaled))
    return grid_winner(grid)


def audit():
    # Individual nonzero remainders are ranks 1..4 on a denominator-five grid.
    # All 15^4 combinations of integer parts cover the geometric chambers.
    count = 0
    for bins in product(range(15), repeat=4):
        points = (0, *sorted(5*b+i+1 for i,b in enumerate(bins)))
        leaders = pure_winners(75, points)
        assert len(leaders) == 1, (points, leaders)
        count += 1
    print(f"{count} geometric chambers passed all five deletion tests", flush=True)
    count = 0
    for bins in product(range(15), repeat=5):
        d = (0, *sorted(6*b+i+1 for i,b in enumerate(bins)))
        # p=d[0], q=d[1] are consecutive marks of one even-gap block.
        # The four marks following them are the other block representatives.
        old = classify(90, d[1:])
        new = classify(90, (d[0], *d[2:]))
        if old != 0:
            assert old % 2 == (1 if new == 0 else new % 2), (d, old, new)
        count += 1
    print(f"{count} geometric chambers passed the six-point substitution test", flush=True)


@lru_cache(maxsize=None)
def choose_mask(m, marks):
    runs = blocks(m, marks)
    if len(runs) == 1:
        return next(x % m for x in runs[0] if 3*x > 3*runs[0][-1]-2*m)
    if len(runs) == 3:
        return choose_three(m,runs) % m
    if len(runs) == 5:
        reps = [r[-1] for r in runs]
        return reps[classify(m,reps)] % m
    return None


def all_masks(n, chooser=choose_mask, complete=False):
    from descent_search import necklaces
    from math import prod
    m = n+1
    assert m % 2 and m % 3 and m % 5
    def selection(marks):
        a = chooser(m, marks)
        if a is None:
            return None
        r = (a-1) % m
        if len(marks) > 1:
            b = chooser(m, tuple(x for x in marks if x != a))
            assert b is not None
            if (a-r-1) % m % 2 != 1-((b-a) % m % 2):
                r = (a+1) % m
        return (m-1-r-1) % m % 2
    selection = lru_cache(maxsize=None)(selection)
    full = boundary = 0
    for bits, period in necklaces(m):
        D = tuple(i for i in range(m) if bits >> i & 1)
        if not D:
            continue
        a = chooser(m, D)
        if a is not None:
            full += 1
            assert m == period
            for j in D:
                if j != a:
                    b = chooser(m, tuple(x for x in D if x != j))
                    assert b is not None and (a-j) % m % 2 == (b-j) % m % 2
        if len(D) == 1:
            continue
        cycle = []
        for i in range(period):
            marks = tuple(sorted((x-i-1) % m for x in D if x not in (i,(i-1) % m)))
            cycle.append(selection(marks))
        assert all(x != 1 or y != 1 for x,y in zip(cycle,cycle[1:]+cycle[:1]))
        if a is None:
            boundary += any(x is not None for x in cycle)
            assert cycle.count(1)*2 == sum(x is not None for x in cycle)
        else:
            assert None not in cycle and cycle.count(1) == n//2
    vertices, simple = n+1, n//2+1
    def visit(pos, marks):
        nonlocal vertices, simple
        if marks:
            inside = selection(marks)
            if inside is not None:
                multiplicity = (marks[0]+1)*(n-1-marks[-1])*prod(b-a-1 for a,b in zip(marks,marks[1:]))
                vertices += multiplicity
                simple += inside*multiplicity
        for j in range(pos,n-1):
            visit(j+2, (*marks,j))
    visit(0,())
    from math import comb
    # K^s=2^s z^(3s)/(1-3z^2)^s. O K^6 has the two extra (1-z^2) factors.
    full_cycles = 0
    for s in (1,3,5):
        d = (m-3*s)//2
        if d >= 0:
            num = 2**s*comb(d+s-1,s-1)*3**d
            assert num % s == 0
            full_cycles += num//s
    d = (m-21)//2
    bnd = 128*sum((d-i+1)*comb(i+5,5)*3**i for i in range(d+1))
    if complete:
        from math import gcd
        necklaces_count = sum(2**gcd(i,m) for i in range(m))//m
        assert full == sum(1 for mask,_ in necklaces(m) if mask)
        assert vertices == 2**n and 4*(simple-1) == 2**m-necklaces_count
    else:
        assert 2*(simple-1) == (n//2)*full_cycles+bnd
    print(f"n={n}, {full} full masks, {boundary} boundary masks, {vertices} vertices, "
          f"simple maximum {simple}, looped maximum {simple-1}", flush=True)
    choose_mask.cache_clear()


def concrete(m):
    n = (m-15)//2
    if m % 2 == 0 or m % 3 == 0 or m % 5 == 0 or n < 0:
        raise ValueError("need odd circle length >= 15 and coprime to 15")
    count = 0
    for cuts in combinations(range(n+4), 4):
        x = [b-a-1 for a,b in zip((-1,)+cuts, cuts+(n+4,))]
        gap = tuple(3+2*u for u in x)
        if any(gap[i:]+gap[:i] < gap for i in range(1,5)):
            continue
        D = [0]
        for g in gap[:-1]:
            D.append(D[-1]+g)
        leaders = pure_winners(m,D)
        assert len(leaders) == 1
        a = D[leaders[0]]
        for j in D:
            if j != a:
                b = choose_three(m,blocks(m,tuple(v for v in D if v != j))) % m
                assert (a-j) % m % 2 == (b-j) % m % 2
        count += 1
    print(f"m={m}, every one of {count} all-odd five-mark necklaces passed", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("lengths", type=int, nargs="*")
    p.add_argument("--audit", action="store_true")
    p.add_argument("--graphs", type=int, nargs="*", default=[])
    args = p.parse_args()
    if args.audit:
        audit()
    for m in args.lengths:
        concrete(m)
    for n in args.graphs:
        all_masks(n)
