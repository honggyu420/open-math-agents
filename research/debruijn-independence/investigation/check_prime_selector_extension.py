"""Replay full selectors that agree with the universal one-/three-block table."""
import argparse
import gzip
from pathlib import Path
from check_prime_selector_five_runs import blocks
from check_prime_selector_five_table import all_masks, choose_mask
from descent_search import necklaces


def check(n):
    m = n+1
    path = Path(__file__).resolve().parent.parent/"certificates"/f"prime-selector-{n}.ranks.gz"
    exceptional = gzip.decompress(path.read_bytes())
    selectors = {}
    pos = 0
    for mask, period in necklaces(m):
        D = tuple(i for i in range(m) if mask >> i & 1)
        if not D or len(blocks(m,D)) < 5:
            continue
        assert period == m
        a = D[exceptional[pos]]
        pos += 1
        for i in range(m):
            selectors[tuple(sorted((x+i) % m for x in D))] = (a+i) % m
    assert pos == len(exceptional)
    def choose(length, D):
        if D in selectors:
            return selectors[D]
        return choose_mask(length, D)
    all_masks(n, choose, complete=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("orders", type=int, nargs="+")
    for n in p.parse_args().orders:
        check(n)
