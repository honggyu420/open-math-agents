"""Verify the exponential repair construction and its all-counts extension."""
import argparse
from collections import defaultdict
from functools import lru_cache
import random

from check_forest_quadratic_ring import count_bits, rotations


def verify(m):
    assert m % 2 and m >= 27
    d, n = m//12, m-1
    rng = random.Random(137*m)
    for _ in range(100_000):
        center = rng.getrandbits(m)
        if all(count_bits(center^z)>2*d+4 for z in list(rotations(center,m))[1:]):
            break
    else:
        raise ValueError(f'No separated center found at circumference {m}')
    mask = (1 << n) - 1
    sites = [[(a*m)//6+2*l for a in range(6)] for l in range(d)]
    phases = [sum((((i-h-1)%m)%2)<<i for i in range(m)) for h in range(m)]
    q = m//3 - (m//3%2 == 0)
    k = 2*((m+1)//4)
    lengths = [q+2*(i<(m-3*q)//2) for i in range(3)]
    start, old_root, new_root = m//12, 0, 0
    for block,length in enumerate(lengths):
        positions = [(start+i)%m for i in range(length)]
        assert len(set(sites[0]) & set(positions)) == 2
        for i,j in enumerate(positions):
            old_root |= (i%2)<<j
            new_root |= ((i%2) ^ (block == lengths.index(q)))<<j
        start = (start+length)%m
    assert new_root in phases

    @lru_cache(None)
    def subtree(depth, j, old_bit):
        # Each child excludes its shared word from its own contribution.
        old = phases[(j+k-2+old_bit)%m]
        assert (old>>j)&1 == old_bit
        costs = []
        for new in phases:
            dy = old^new
            if not ((dy>>j)&1):
                continue
            additional = 0
            if depth < d:
                additional = sum(subtree(depth+1,y,(old>>y)&1) for y in sites[depth] if (dy>>y)&1)
            costs.append(count_bits(dy)-1+additional)
        return min(costs)

    optimum = min(count_bits(old_root^new) +
                  sum(subtree(1,j,(old_root>>j)&1) for j in sites[0] if ((old_root^new)>>j)&1)
                  for new in phases)
    assert optimum == q+(k-1)*(3**d-1)

    before, first, tree_words, origin = set(), set(), set(), {}
    original_counts, tree_masks = defaultdict(int), set()

    def build(depth, flips, old, new):
        tree_masks.add(flips)
        for i,z in enumerate(rotations(center^flips,m)):
            w = z & mask
            tree_words.add(w)
            if (old>>i)&1:
                if w not in before:
                    original_counts[flips] += 1
                    original_counts[flips^(1<<(n-i))] += 1
                before.add(w)
            if (new>>i)&1:
                first.add(w)
            if ((old^new)>>i)&1:
                origin[w] = (flips,i)
        if depth == d:
            return
        for j in sites[depth]:
            a,b = (old>>j)&1,(new>>j)&1
            child_old = phases[(j+k-2+a)%m]
            child_new = child_old if a == b else min((v for v in phases if ((v>>j)&1)==b),
                                                      key=lambda v:count_bits(v^child_old))
            build(depth+1,flips^(1<<(n-j)),child_old,child_new)

    build(0,0,old_root,new_root)
    assert original_counts[0] == (m-3)//2
    assert all(original_counts[t] == (m-1)//2 for t in tree_masks if t)
    assert max(v for t,v in original_counts.items() if t not in tree_masks) <= 7
    assert len(before^first) == optimum
    assert len(tree_words) == m*(6**(d+1)-1)//5 - ((6**(d+1)-1)//5-1)

    def neighbors(w):
        return (2*w&mask, (2*w+1)&mask, w//2, w//2+(1<<(n-1)))

    for selected in (before,first):
        assert all(y==w or y not in selected for w in selected for y in neighbors(w))
    change = defaultdict(int)
    for w in before^first:
        flips,i = origin[w]
        amount = 1 if w in first else -1
        change[flips] += amount
        change[flips^(1<<(n-i))] += amount

    final = set(first)
    for flips in [t for t,v in change.items() if v<0]:
        tree_masks.add(flips)
        for i,z in enumerate(rotations(center^flips,m)):
            if change[flips] >= 0:
                break
            if i%2 == 0:
                continue
            w = z&mask
            if w in tree_words or w in final or any(y in final for y in neighbors(w)):
                continue
            final.add(w)
            change[flips] += 1
            change[flips^(1<<(n-i))] += 1
        assert change[flips] >= 0

    # Rebuild actual circle identities from the physical changes for the final audit.
    physical = defaultdict(int)
    for w in before^final:
        amount = 1 if w in final else -1
        for extra in (0,1<<n):
            physical[min(rotations(w|extra,m))] += amount
    assert all(v>=0 for v in physical.values())
    assert physical[min(rotations(center,m))] == 1
    assert all(y==w or y not in final for w in final for y in neighbors(w))
    assert len(before^final) <= 2*optimum and len(final)>len(before)
    print(f'circumference {m}, depth {d}, exact sharpness-preserving repair {optimum:,}, '
          f'all-counts repair {len(before^final):,}, total gain {len(final)-len(before):,}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('circumference',nargs='*',type=int,default=[33,45,57])
    for circumference in parser.parse_args().circumference:
        verify(circumference)
