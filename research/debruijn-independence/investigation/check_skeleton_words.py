"""Check skeleton incidences and the induced word rule without using the SAT encoding."""
import argparse
from functools import lru_cache
import gzip
from math import comb, isqrt
from pathlib import Path
from random import Random

from check_skeleton_lift import records
from skeleton_lift import chooser, coordinates


def bits(x):
    return bin(x).count("1")


def load_and_check(m, payload):
    rows = {}
    pure = almost = 0
    for i, key in enumerate(records(m)):
        rank = payload[i]
        if key[0]%2:
            assert rank < len(key)
            pure += 1
        else:
            assert rank < 2
            almost += 1
        rows[key] = rank
    expected_pure = 1 + sum(comb((m-k-2)//2, k-1)//k for k in range(3,m//3+1,2))
    expected_almost = sum(comb((m-k-1)//2, k-1) for k in range(2,(m+1)//3+1,2))
    assert len(payload) == len(rows) and (pure, almost) == (expected_pure, expected_almost)

    def child_leader(points):
        gaps = tuple((points[(i+1)%len(points)]-x)%m or m for i,x in enumerate(points))
        evens = [i for i,v in enumerate(gaps) if v%2==0]
        if evens:
            assert len(evens)==1
            q = evens[0]
        else:
            q = min(range(len(gaps)), key=lambda i: gaps[i:]+gaps[:i])
        label = rows[gaps[q:]+gaps[:q]]
        return points[(q+label)%len(points)]

    count = 0
    for key, rank in rows.items():
        s = coordinates(key)
        tests = range(len(s)) if key[0]%2 else (0,1)
        for j in tests:
            if j == rank:
                continue
            lower = child_leader(s[:j]+s[j+1:])
            assert (s[rank]-s[j])%m%2 == (lower-s[j])%m%2
            count += 1
    return rows, count


def check_words(m, rows, samples, seed):
    n=m-1
    wordmask=(1<<n)-1
    circlemask=(1<<m)-1
    choose=chooser(m, rows.__getitem__)
    @lru_cache(maxsize=150000)
    def selected(word, loops):
        visible=word & ~(word>>1) & ((1<<(n-1))-1)
        if not visible:
            return bits(word)%2 == int(loops)
        marks=tuple(i for i in range(n-1) if visible>>i&1)
        return choose(marks)%2 == 1

    rng=Random(seed)
    def circles():
        if samples is None:
            yield from range(1<<m)
            return
        yield 0
        yield circlemask
        for a in range(1,m):
            yield (1<<a)-1
        for _ in range(samples):
            yield rng.getrandbits(m)

    def rotations(circle):
        at=circle
        for _ in range(m):
            # Drop the high bit. The low bit is the first retained letter.
            yield at & wordmask
            at=((at>>1) | ((at&1)<<(m-1))) & circlemask

    circle_count=0
    for circle in circles():
        windows=list(rotations(circle))
        for loops in (False, True):
            b=[selected(w,loops) for w in windows]
            if circle in (0,circlemask):
                assert all(v == (not loops) for v in b)
            else:
                assert sum(b)==n//2
                assert all(not (b[i] and b[(i+1)%m]) for i in range(m))
        circle_count+=1

    # Independently enumerate de Bruijn edges and cardinality when the graph
    # fits, or check the two outgoing shifts of actual random 52-letter words.
    words=range(1<<n) if samples is None else (rng.getrandbits(n) for _ in range(8*samples))
    total=[0,0]
    for w in words:
        for loops in (False,True):
            if selected(w,loops):
                total[int(loops)]+=1
                for appended in (0,1):
                    neighbor=(w>>1)|(appended<<(n-1))
                    if neighbor != w or loops:
                        assert not selected(neighbor,loops)
    if samples is None:
        optimum=(m-1)*((1<<m)-2)//(4*m)
        assert total==[optimum+1,optimum]
    return circle_count, total if samples is None else None


if __name__ == "__main__":
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("m",type=int)
    args.add_argument("certificate",type=Path)
    args.add_argument("--samples",type=int,help="random rooted circles, plus structured cases (default exhaustive)")
    args.add_argument("--seed",type=int,default=52197)
    options=args.parse_args()
    if options.m < 5 or any(options.m % p == 0 for p in range(2,isqrt(options.m)+1)):
        args.error("choose a prime circumference of at least five")
    raw=options.certificate.read_bytes()
    if options.certificate.suffix==".gz":
        raw=gzip.decompress(raw)
    table,checks=load_and_check(options.m,raw)
    print(f"m={options.m}: all {len(table)} skeleton records passed {checks} required deletions",flush=True)
    count,totals=check_words(options.m, table, options.samples, options.seed)
    print(f"m={options.m}: {count} physical circles passed both conventions",flush=True)
    if totals is not None:
        print(f"Direct vertex totals: simple {totals[0]}, loop-retained {totals[1]}")
