"""Independently reconstruct the all-gap lift using both sides of every physical split."""
import argparse
import gzip
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from skeleton_lift import chooser, coordinates, skeleton_key
from synthesize_prime_selector import small_necklaces


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for cuts in combinations(range(total+parts-1), parts-1):
        yield tuple(b-a-1 for a,b in zip((-1,)+cuts,cuts+(total+parts-1,)))


def records(m):
    for k in range(1, m//3+1, 2):
        for counts in compositions((m-3*k)//2, k):
            gaps = tuple(3+2*v for v in counts)
            if all(gaps <= gaps[i:]+gaps[:i] for i in range(1,k)):
                yield gaps
    for k in range(2, (m+1)//3+1, 2):
        for counts in compositions((m-3*k+1)//2, k):
            yield tuple(3+2*v-(i==0) for i,v in enumerate(counts))


def canonical(m, marks):
    """Return the normalized physical positions and offset of a minimal rotation."""
    normalized, start = min((tuple((q-p)%m for q in marks[i:]+marks[:i]), p)
                            for i,p in enumerate(marks))
    return normalized, start


def groups(m, marks):
    # Begin after an odd gap and append clockwise, so a block may cross site zero.
    start = next(i for i,p in enumerate(marks) if (p-marks[i-1])%m%2 or len(marks)==1)
    order = marks[start:]+marks[:start]
    result = []
    for i,p in enumerate(order):
        if i==0 or (p-order[i-1])%m%2:
            result.append([])
        result[-1].append(p)
    return result


def verify(m, raw, full=True):
    order = tuple(records(m))
    assert len(raw)==len(order)
    table = dict(zip(order,raw))
    counts = {"masks": 0, "deletions": 0, "splits": 0}
    production = chooser(m, table.__getitem__)

    def projected(markset):
        s, offset = canonical(m, tuple(sorted(markset)))
        return (solve(s)+offset)%m

    @lru_cache(maxsize=None)
    def solve(s):
        group = groups(m,s)
        if len(s)-len(group) <= 1:
            key,i = skeleton_key(m,s)
            rank = table[key]
            assert rank < len(s) and (all(v%2 for v in key) or rank < 2)
            return s[(i+rank)%len(s)]

        def top(parts):
            largest = max(len(g) for g in parts)
            return projected(g[-1] for g in parts if len(g)==largest)

        representative = top(group)
        options = set(next(g for g in group if representative==g[-1]))
        for i,g in enumerate(group):
            for split in range(1,len(g)):
                parts = group[:i]+[g[:split],g[split:]]+group[i+1:]
                observed = top(parts)
                probe = (g[split-1]+1)%m
                assert probe not in s
                parity = (observed-probe)%m%2
                options = {a for a in options if (a-probe)%m%2 == parity}
                counts["splits"] += 1
        assert len(options)==1, (m,s,options)
        return options.pop()

    def check(s):
        selected = projected(s)
        assert selected == production(s)
        rotated = tuple(sorted((p+1)%m for p in s))
        assert production(rotated)==(selected+1)%m
        for i,j in enumerate(s):
            if selected==j:
                continue
            lower = projected(s[:i]+s[i+1:])
            assert (selected-j)%m%2 == (lower-j)%m%2, (m,s,j,selected,lower)
            counts["deletions"] += 1
        counts["masks"] += 1

    if full:
        for mask in small_necklaces(m, m//2):
            if mask:
                check(tuple(i for i in range(m) if mask>>i&1))
    else:
        for key in order:
            check(coordinates(key))
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skeleton-only", action="store_true")
    parser.add_argument("m", type=int)
    parser.add_argument("ranks", type=Path, help="gzip, pure then almost-pure gap-order ranks")
    args = parser.parse_args()
    print(verify(args.m, gzip.decompress(args.ranks.read_bytes()), not args.skeleton_only))
