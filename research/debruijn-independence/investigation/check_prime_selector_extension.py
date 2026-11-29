"""Replay full selectors that agree with the universal one-/three-block table."""
import argparse
import gzip
from pathlib import Path
from math import comb
from synthesize_prime_selector import small_necklaces
from check_prime_selector_five_runs import blocks
from check_prime_selector_five_table import all_masks, choose_mask
from descent_search import necklaces


def check(n, limit=None):
    m = n+1
    suffix = "" if limit is None else f"-at-most-{limit}"
    path = Path(__file__).resolve().parent.parent/"certificates"/f"prime-selector-{n}{suffix}.ranks.gz"
    def circles():
        if limit is None:
            return (mask for mask, _ in necklaces(m))
        return small_necklaces(m,limit)
    exceptional = gzip.decompress(path.read_bytes())
    selectors = {}
    pos = 0
    for mask in circles():
        D = tuple(i for i in range(m) if mask >> i & 1)
        if not D or len(blocks(m,D)) < 5:
            continue
        a = D[exceptional[pos]]
        pos += 1
        for i in range(m):
            selectors[tuple(sorted((x+i) % m for x in D))] = (a+i) % m
    assert pos == len(exceptional)
    def choose(length, D):
        if D in selectors:
            return selectors[D]
        return choose_mask(length, D)
    if limit is None:
        all_masks(n, choose, complete=True)
    else:
        count = 0
        for mask in circles():
            if not mask:
                continue
            D = tuple(i for i in range(m) if mask >> i & 1)
            a = choose(m,D)
            assert a in D
            for j in D:
                if j != a:
                    b = choose(m,tuple(x for x in D if x!=j))
                    assert (a-j) % m % 2 == (b-j) % m % 2
            count += 1
        def binom(i):
            return comb(m,i) if i <= m else 0
        numerator = n//2*sum(binom(2*k) for k in range(1,limit+1))
        numerator += (limit+1)*binom(2*limit+2)
        looped, rem = divmod(numerator,m)
        assert rem == 0
        vertices = sum(binom(2*k+1) for k in range(limit+1))
        print(f"n={n}, at most {limit} descents, {count} full marker necklaces, "
              f"{vertices} vertices, simple {looped+1}, looped {looped}", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("orders", type=int, nargs="+")
    p.add_argument("--max-marks",type=int)
    args = p.parse_args()
    for n in args.orders:
        check(n,args.max_marks)
