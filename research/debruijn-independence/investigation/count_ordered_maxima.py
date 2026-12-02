"""Count simple sharp sets with the ordered-word orientation fixed, then restore reversal."""
from functools import lru_cache
from collections import defaultdict, Counter
import sys

def formula(n):
    """Encode every nonconstant primitive circle using the word membership variables."""
    N = 1 << n
    M = 2 * N
    units = []
    clauses = set()
    exc = {2 ** j - 1 for j in range(1, n, 2)}
    for w in range(N):
        if w & ~(w << 1) & 2 * (N - 1) // 3 == 0 and w not in exc:
            units.append(w + 1)
    seen = set()
    for x in range(M):
        if x in seen:
            continue
        ws = []
        v = x
        while v not in seen:
            seen.add(v)
            ws.append(v % N + 1)
            v = 2 * v % M + (v >> n)
        if len(ws) < 2:
            continue
        edges = list(zip(ws, ws[1:] + ws[:1]))
        for (i, (a, b)) in enumerate(edges):
            clauses.add(tuple(sorted({-a, -b})))
            for (c, d) in edges[:i]:
                clauses.add(tuple(sorted({a, b, c, d})))
    return (clauses, units)

def reduce(cnf, units, n):
    """Propagate units and complementary literal pairs, retaining the count of free bits."""
    free = 0
    while True:
        decided = set(units)
        if any((-s in decided for s in decided)):
            return (None, 0)
        remaining = []
        new = []
        for c in cnf:
            if any((s in decided for s in c)):
                continue
            cc = tuple((s for s in c if -s not in decided))
            if not cc:
                return (None, 0)
            if len(cc) == 1:
                new.extend(cc)
            else:
                remaining.append(cc)
        used = {abs(s) for c in remaining for s in c} | set(map(abs, new))
        free += n - len(decided) - len(used)
        cnf = set(remaining)
        units = set(new)
        n = len(used)
        if units:
            continue
        parent = {}

        def root(a):
            while a in parent:
                b = parent[a]
                a = b
            return a
        binary = {c for c in cnf if len(c) == 2}
        for (a, b) in binary:
            if tuple(sorted((-a, -b))) in binary:
                (i, j) = (root(a), root(-b))
                if i == j:
                    continue
                if i == -j:
                    return (None, 0)
                if abs(j) > abs(i):
                    (i, j) = (j, i)
                parent[i] = j
                parent[-i] = -j
        if not parent:
            return (tuple(sorted(cnf)), free)
        n -= len(parent) // 2
        fresh = set()
        for c in cnf:
            a = {root(s) for s in c}
            if any((-s in a for s in a)):
                continue
            if len(a) == 1:
                units.update(a)
            else:
                fresh.add(tuple(sorted(a)))
        cnf = fresh

def solve(n):
    (cnf, units) = formula(n)
    stats = [0]

    @lru_cache(maxsize=30000)
    def core(cnf):
        """Multiply over disconnected clause sets and branch within a connected one."""
        if not cnf:
            return 1
        stats[0] += 1
        counts = Counter()
        by = defaultdict(set)
        for (i, c) in enumerate(cnf):
            for s in c:
                by[abs(s)].add(i)
                counts[abs(s)] += 2 ** (4 - len(c))
        touched = set()
        groups = []
        for start in by:
            if start in touched:
                continue
            cc = set()
            q = [start]
            touched.add(start)
            while q:
                v = q.pop()
                for i in by[v]:
                    if i in cc:
                        continue
                    cc.add(i)
                    for s in cnf[i]:
                        w = abs(s)
                        if w not in touched:
                            q.append(w)
                            touched.add(w)
            groups.append(cc)
        if len(groups) > 1:
            prod = 1
            for cc in groups:
                prod *= core(tuple((cnf[i] for i in sorted(cc))))
            return prod
        v = max(counts, key=counts.get)
        tot = 0
        for i in (-v, v):
            (c, f) = reduce(cnf, [i], len(by))
            if c is not None:
                tot += core(c) << f
        return tot
    (c, f) = reduce(cnf, units, 1 << n)
    print('init', n, len(c), len({abs(x) for t in c for x in t}), f, flush=True)
    ans = core(c) << f
    print(n, 'norm', ans, 'total', 2 * ans, 'nodes', stats[0], flush=True)
if __name__ == '__main__':
    for order in map(int, sys.argv[1:] or ('4', '6', '8', '10')):
        solve(order)
