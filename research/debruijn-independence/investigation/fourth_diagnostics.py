"""Compute fourth-layer demands after the explicit three-layer affine choices."""
from collections import Counter
from functools import cache
from itertools import combinations
import sys
from check_first_layers import canonical, construct, gap_word


def counts(n):
    labels = construct(n)
    m = n+1
    root = "0" * (n-1)
    @cache
    def color(v):
        c, u = 0, root
        for ch in v:
            x = u+ch
            c ^= 1 ^ (x in labels) ^ (u == root)
            u = x[1:]
        return c
    def gap_needed(ds):
        a = ds[0]
        if a == 1:
            return 0
        w = gap_word(ds)
        s = w[a:] + w[0]
        start = "0"*(a-2) + s[:-1]
        end = s[1:] + "0"*(a-2)
        assert len(start) == len(end) == n-1
        return (a-1) % 2 ^ color(start) ^ color(end)
    covered = {canonical(x+"1") for x in labels if x.count("1") == 3}
    seen, hist, examples = set(), Counter(), []
    for i,j,k in combinations(range(1,m),3):
        ds = canonical((i,j-i,k-j,m-k))
        if ds in seen:
            continue
        seen.add(ds)
        bit = int(canonical(gap_word(ds)) in covered)
        needed = tuple(gap_needed((ds+ds)[i:i+4]) for i in range(4))
        hist[(bit,sum(needed))] += 1
        if bit+sum(needed) != 1:
            examples.append((ds,bit,needed))
    return dict(sorted(hist.items())), sorted(examples)[:3]


if __name__ == "__main__":
    for n in map(int,sys.argv[1:]):
        print(n,*counts(n),flush=True)
