"""Whole-block votes and the unlimited five-block extension."""
from collections import Counter
from functools import lru_cache
from random import Random

from check_contextual_seven import BASES, TARGETS, chamber, children, contextual_low, normalized_grid, realize
from check_prime_selector_five_runs import blocks
from check_prime_selector_five_table import choose_mask
from descent_search import necklaces
from universal_eight import make_selector


def grouped(m, s):
    return tuple(tuple(x % m for x in run) for run in blocks(m, s))


@lru_cache(maxsize=200000)
def whole(m, s):
    runs = grouped(m, s)
    votes = []
    for c in runs:
        q = tuple(x for x in s if x not in c)
        w = contextual_low(m, q)
        votes.append((w-c[0]) % m % 2)
    possible = [c for c in runs if all(c == a or (c[0]-a[0]) % m % 2 == bit
                                       for a, bit in zip(runs, votes))]
    assert len(possible) == 1, (m, s, votes, possible)
    return possible[0], tuple(votes)


def right_end_data(m, s):
    runs = grouped(m, s)
    pure = tuple(sorted(c[-1] for c in runs))
    old = choose_mask(m, pure)
    return next(i for i,c in enumerate(runs) if c[-1] == old), runs, pure


def audit_bulk(m, s):
    old, runs, pure = right_end_data(m, s)
    win, actual = whole(m, s)
    expected = tuple((choose_mask(m, tuple(z for z in pure if z != c[-1])) - c[-1]) % m % 2
                     for c in runs)
    changes = [i for i in range(5) if actual[i] != expected[i]]
    assert not changes or changes == [(old+1)%5]
    if changes:
        j = changes[0]
        assert (expected[j], actual[j]) == (0,1) and win == runs[(old+2)%5]
    else:
        assert win == runs[old]
    crossings = 0
    for k,c in enumerate(runs):
        if c == win or len(c) == 1:
            continue
        for j in c:
            q = tuple(x for x in s if x != j)
            lo, _ = whole(m,q)
            if lo[0] not in c:
                continue
            assert actual[k] == 1 and j == c[-1]
            crossings += 1
    return bool(changes), crossings


def extended(partial):
    @lru_cache(maxsize=200000)
    def elect(m, s):
        pinned = partial(m, s)
        if pinned is not None:
            return pinned
        runs = grouped(m, s)
        if len(runs) != 5:
            return None
        c, votes = whole(m, s)
        if len(c) == 1:
            return c[0]
        external = votes[runs.index(c)]
        right = []
        for j in c:
            q = tuple(x for x in s if x != j)
            child, _ = whole(m, q)
            if child[0] not in c:
                right.append(external == 0)
            else:
                w = elect(m, q)
                right.append((w-j)%m%2 == 0)
        assert all(a >= b for a,b in zip(right,right[1:]))
        i = sum(right)
        return c[max(0,i-1)]  # Any mark at the 1-to-0 threshold is admissible.
    return elect


def context_cases():
    count = Counter()
    for base in BASES:
        for u in range(base[0], base[1]):
            raw = tuple(sorted([2*x for x in base] + [2*u+1]))
            grid = normalized_grid(150,raw,6)
            m,s = realize(grid,(0,1,0,1,0,0),6)
            x,j,r,b,y,c = s
            assert chamber(m,(x,r,b,y,c)) in TARGETS
            old,runs,pure = right_end_data(m,s)
            assert runs[old] == (x,) and runs[(old+2)%5] == (r,)
            new,votes = whole(m,s)
            assert new == (r,) and votes[old] == 0 and votes[(old+2)%5] == 1
            assert audit_bulk(m,s)[0]
            count[tuple(base)] += 1
            yield m,s
    assert sorted(count.values()) == [21,22]


def direct():
    lower = make_selector()
    def partial(m,s):
        return lower(m,s) if len(s) <= 8 or len(blocks(m,s)) <= 3 else None
    elect = extended(partial)
    counts = Counter()
    def physical(m,s):
        if len(blocks(m,s)) != 5:
            return
        changed, crossing = audit_bulk(m,s)
        counts['masks'] += 1
        counts['corrected'] += changed
        counts['losing-to-winning deletions'] += crossing
        w = elect(m,s)
        winning,_ = whole(m,s)
        assert w in winning
        for j,q in zip(s,children(s)):
            if j == w:
                continue
            v = elect(m,q)
            assert (w-j)%m%2 == (v-j)%m%2
            counts['deletions'] += 1
        shift = 87 % m
        assert elect(m,tuple(sorted((a+shift)%m for a in s))) == (w+shift)%m
    for m in (17,19,23,29):
        for mask,_ in necklaces(m):
            if mask:
                physical(m,tuple(i for i in range(m) if mask>>i & 1))
    rng = Random(5105731)
    for m,s in context_cases():
        for t in range(24):
            vals = set(s)
            for _ in range(1+t%12):
                current = tuple(sorted(vals))
                c = rng.choice(grouped(m,current))
                # Preserve the five blocks while sampling interior and earlier points.
                lifted = [c[0]] + [c[0]+(x-c[0])%m for x in c[1:]]
                k = rng.randrange(len(c))
                if k:
                    gap = lifted[k]-lifted[k-1]
                else:
                    others = [a for a in current if a not in c]
                    gap = min((c[0]-a)%m for a in others)
                if gap >= 6:
                    vals.add((lifted[k]-2*rng.randint(1,(gap-2)//2))%m)
            physical(m,tuple(sorted(vals)))
    print('direct physical checks',dict(counts),flush=True)


if __name__ == '__main__':
    direct()
