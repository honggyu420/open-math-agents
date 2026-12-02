"""Verify punctured unit-gap slot witnesses and sample their geometric blow-ups."""
import argparse
import gzip
from functools import lru_cache
from pathlib import Path
from random import Random

from skeleton_lift import chooser, coordinates, skeleton_key


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total+1):
        for rest in compositions(total-first, length-1):
            yield (first,)+rest


def records(k):
    for size in range(1, k, 2):
        for excess in compositions((k-size)//2, size):
            gs = tuple(1+2*x for x in excess)
            if all(gs <= gs[i:]+gs[:i] for i in range(1, size)):
                yield gs
    for size in range(2, k, 2):
        for excess in compositions((k-size-1)//2, size):
            yield (2+2*excess[0],)+tuple(1+2*x for x in excess[1:])


def load(k, payload):
    table = {}
    for gs, rank in zip(records(k), payload):
        table[gs] = rank
    fib = [0,1]
    for _ in range(k):
        fib.append(fib[-1]+fib[-2])
    # Pure proper necklaces are nonempty matchings on the k-cycle.
    assert len(table) == len(payload) == (fib[k-1]+fib[k+1]-1)//k+fib[k-1]
    tested = 0
    for gs, rank in table.items():
        assert rank < (2 if gs[0]%2 == 0 else len(gs))
        s = coordinates(gs)
        for j in ((0,1) if gs[0]%2 == 0 else range(len(s))):
            if j == rank:
                continue
            t = s[:j]+s[j+1:]
            key, root = skeleton_key(k, t)
            lower = t[(root+table[key]) % len(t)]
            assert (s[rank]-s[j])%k%2 == (lower-s[j])%k%2
            tested += 1
    return table, tested


def blowup(m, k, table):
    def project(g):
        return (2*k*g+m)//(2*m)

    @lru_cache(None)
    def rule(gs):
        slots = tuple(map(project, gs))
        assert sum(slots) == k and all((g-s)%2 == 0 for g,s in zip(gs, slots))
        if gs[0]%2 == 0:
            if slots[0] == 0:
                if len(gs) == 2:
                    return 1
                lower = (gs[-1]+gs[0]+gs[1],)+gs[2:-1]
                return 1-rule(lower)
            if len(gs) == k-1:
                assert slots==(2,)+(1,)*(k-2)
                score = best_score = winner = 0
                for i, gap in enumerate(gs[1:], 1):
                    score += k*gap-m
                    if score > best_score:
                        winner, best_score = i, score
                return 1-winner%2
            return table[slots]
        if len(gs) == k:
            assert slots==(1,)*k
            score = best_score = winner = 0
            for i, gap in enumerate(gs[:-1], 1):
                score += k*gap-m
                if score > best_score:
                    winner, best_score = i, score
            return winner
        root = min(range(len(slots)), key=lambda i: slots[i:]+slots[:i])
        key = slots[root:]+slots[:root]
        return (root+table[key])%len(slots)

    return chooser(m, rule)


def geometric_checks(k, table, samples):
    rng = Random(131*k)
    scale = 96*k+1
    m = k*scale+2
    choose = blowup(m, k, table)
    count = 0
    for case in range(samples):
        clusters = []
        for i in range(k):
            center = scale*i+12+2*rng.randrange(-3,4)
            clusters.append((center, center+2, center+4))
        if case % 4 == 0:
            s = tuple(rng.choice(row) for row in clusters)
        elif case % 4 == 1:
            s = tuple(x for row in clusters for x in row)
        elif case % 4 == 2:
            s = tuple(rng.choice(row) for row in clusters if rng.randrange(3))
        else:
            s = tuple(x for row in clusters for x in row if rng.randrange(3)==0)
        if not s:
            continue
        winner = choose(s)
        for j, point in enumerate(s):
            if point != winner:
                lower = choose(s[:j]+s[j+1:])
                assert (winner-point)%m%2 == (lower-point)%m%2
                count += 1
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slots", type=int)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--samples", type=int, default=24)
    args = parser.parse_args()
    rows, tests = load(args.slots, gzip.decompress(args.certificate.read_bytes()))
    print(f"{args.slots} slots: {len(rows)} records, {tests} complete ordinal deletion checks", flush=True)
    print(f"{geometric_checks(args.slots, rows, args.samples)} physical deletion checks", flush=True)
