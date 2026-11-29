"""Sweep the parity-compatible matching problem by Hamming weight.

Every placement is a labeled edge. The search backtracks if two paths require
the same necklace, or if a determined context color prevents later placements.
"""
from functools import lru_cache
from itertools import combinations
from collections import Counter, defaultdict
import argparse

@lru_cache(maxsize=None)
def necklace(x, m):
    return min(((x << j) | (x >> (m-j))) & ((1 << m)-1) for j in range(m))


def paths(n):
    layers = defaultdict(dict)
    for k in range(1, n+1):
        for sites in combinations(range(n), k):
            if sites[0] != 0:
                break
            s = sum(1 << i for i in sites)
            labels = tuple(s << j for j in range(n-s.bit_length()+1))
            layers[k][s] = labels
    return layers


def solve(n, node_cap, variant, loops, prove):
    m = n+1
    edges = (1 << n)-1
    tail_mask = (1 << (n-1))-1
    omitted = set() if loops else {0, (1<<m)-1, 3, necklace(((1<<m)-1)^3,m)}
    layers = paths(n)
    colors = {0: 0}
    chosen = set()
    matched = set()
    if loops:
        chosen.add(0)
        matched.update((0,1))
    states = Counter()
    reason = Counter()
    capped = [False]
    def bias(u):
        return not loops and u in (0, tail_mask)
    def visit(k):
        states[k] += 1
        if sum(states.values()) > node_cap:
            capped[0] = True
            return False
        if k == m:
            return True
        obligations = []
        required = []
        nodes = set()
        updates = []
        for s, labels in layers[k].items():
            left, right = labels[0] >> 1, labels[-1] & tail_mask
            lower = necklace(labels[0] << 1, m)
            nodes.add(lower)
            q = colors[left] ^ colors[right] ^ (len(labels)%2)
            for w in labels:
                q ^= bias(w >> 1)
            if q:
                required.append(lower)
                candidates = [(w, necklace((w<<1)|1,m)) for w in labels]
                candidates = [(w,z) for w,z in candidates if z not in omitted]
                if variant == 'reverse': candidates.reverse()
                if variant == 'center': candidates.sort(key=lambda a:abs(labels.index(a[0]) - (len(labels)-1)/2))
                obligations.append((labels, candidates))
            updates.append((q,labels))
        if len(required)!=len(set(required)) or set(required) != nodes - matched - omitted:
            reason['run parity'] += 1
            return False
        obligations.sort(key=lambda t:len(t[1]))
        def assign(j):
            if j < len(obligations):
                for w,z in obligations[j][1]:
                    if z in matched:
                        continue
                    matched.add(z)
                    chosen.add(w)
                    if assign(j+1): return True
                    chosen.remove(w)
                    matched.remove(z)
                    if capped[0]:return False
                reason['no distinct placement'] += 1
                return False
            new = []
            for _, labels in updates:
                val = colors[labels[0] >> 1]
                for w in labels[:-1]:
                    val ^= 1 ^ bias(w >> 1) ^ (w in chosen)
                    u = w & tail_mask
                    colors[u] = val
                    new.append(u)
            if (loops or colors.get(tail_mask,0)==0) and visit(k+1):return True
            for u in new: del colors[u]
            return False
        return assign(0)
    yes = visit(1)
    print(f'n={n} solved={yes} capped={capped[0]} deepest={max(states)} states={sum(states.values())}',dict(reason))
    if yes:
        N = len({necklace(x,m) for x in range(1<<m)})
        selected = {w for w in range(1<<n) if ((colors[w>>1] ^ bias(w>>1)) < colors[w & tail_mask]) or (not loops and w in (0, edges))}
        assert len(selected) == (1<<(n-1))-N//4+(not loops)
        assert all((y not in selected) or (not loops and y == w) for w in selected for y in ((w<<1)&edges, ((w<<1)&edges)|1))
        assert all((w in chosen) == (1 ^ colors[w >> 1] ^ colors[w & tail_mask] ^ bias(w>>1)) for w in range(1<<n))
        if prove:print('matching:',*[format(w,f'0{n}b') for w in sorted(chosen)])
    return yes

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('orders',nargs='+',type=int)
    p.add_argument('--budget',type=int,default=10000)
    p.add_argument('--placements',choices=['left','reverse','center'],default='left')
    p.add_argument('--loops',action='store_true')
    p.add_argument('--show',action='store_true')
    args=p.parse_args()
    for n in args.orders:solve(n,args.budget,args.placements,args.loops,args.show)
