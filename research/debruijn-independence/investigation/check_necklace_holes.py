"""Test loop-retained necklace matching holes and the remaining binary implications."""
from collections import deque
from random import Random
import argparse


def partitions(n):
    size = 1 << n
    parts, orbit_ids = [], []
    for parity in (0, 1):
        cycles = []
        ids = [-1] * size
        for start in range(size):
            if ids[start] >= 0:
                continue
            v = start
            cycle = []
            while ids[v] < 0:
                cycle.append(v)
                ids[v] = len(cycles)
                v = (2*v + ((bin(v).count('1') % 2) ^ parity)) % size
            assert v == start and len(cycle) % 2
            cycles.append(cycle)
        parts.append(cycles)
        orbit_ids.append(ids)
    return parts, orbit_ids


def sample_matching(parts, ids, rng):
    left = list(range(len(parts[0])))
    rng.shuffle(left)
    options = [rng.sample(row, len(row)) for row in parts[0]]
    assigned = {}
    for index, src in enumerate(left, 1):
        queue = deque([src])
        before = {src: None}
        used = set()
        while queue:
            a = queue.popleft()
            for w in options[a]:
                b = ids[1][w]
                if b in used:
                    continue
                used.add(b)
                if b not in assigned:
                    while True:
                        assigned[b] = (a, w)
                        if before[a] is None:
                            break
                        a, b, w = before[a]
                    queue.clear()
                    break
                other, _ = assigned[b]
                if other not in before:
                    before[other] = (a, b, w)
                    queue.append(other)
        assert len(assigned) == index, "no augmenting path for this allowed edge set"
    assert len(assigned) == len(left) == len(parts[1])
    return {w for _, w in assigned.values()}


def all_matchings(parts, ids):
    order = sorted(parts[0], key=len)
    def visit(i, used, path):
        if i == len(order):
            yield set(path)
            return
        for w in order[i]:
            b = ids[1][w]
            if b not in used:
                yield from visit(i+1, used | {b}, path+[w])
    yield from visit(0, set(), [])


def components(graph, reverse):
    seen = set()
    finish = []
    for root in range(len(graph)):
        if root in seen:
            continue
        stack = [(root, False)]
        while stack:
            v, after = stack.pop()
            if after:
                finish.append(v)
            elif v not in seen:
                seen.add(v)
                stack.append((v, True))
                stack.extend((t, False) for t in graph[v] if t not in seen)
    group = [-1] * len(graph)
    for label, root in enumerate(reversed(finish)):
        if group[root] >= 0:
            continue
        group[root] = label
        stack = [root]
        while stack:
            v = stack.pop()
            for t in reverse[v]:
                if group[t] < 0:
                    group[t] = label
                    stack.append(t)
    return group


def solve(n, parts, holes, simple=False, extra_zeros=()):
    size = 1 << n
    pairs = [[] for _ in range(size)]
    steps = []
    for partition in parts:
        for row in partition:
            if simple and len(row)==1:
                continue
            at, = (i for i, w in enumerate(row) if w in holes)
            path = row[at+1:] + row[:at]
            for u, v in zip(path[::2], path[1::2]):
                pairs[u].append(v)
                pairs[v].append(u)
            steps.extend(zip(path[1:-1:2], path[2::2]))
    # A signed orientation literal at each remaining word.
    lit = [-1]*size
    count = 0
    for w in range(size):
        if w in holes or lit[w] >= 0:
            continue
        stack = [w]
        lit[w] = 2*count
        count += 1
        while stack:
            v = stack.pop()
            assert len(pairs[v]) == (1 if simple and v in (0,size-1) else 2)
            for t in pairs[v]:
                if lit[t] < 0:
                    lit[t] = lit[v]^1
                    stack.append(t)
                else:
                    assert lit[t] == lit[v]^1
    g, rev = ([[] for _ in range(2*count)] for _ in range(2))
    for u, v in steps:
        for a, b in [(lit[u], lit[v]^1), (lit[v], lit[u]^1)]:
            g[a].append(b)
            rev[b].append(a)
    if simple:
        for v in (0,size-1):
            g[lit[v]^1].append(lit[v])
            rev[lit[v]].append(lit[v]^1)
    for w in extra_zeros:
        if lit[w] >= 0:
            g[lit[w]].append(lit[w]^1)
            rev[lit[w]^1].append(lit[w])
    scc = components(g, rev)
    if any(scc[j] == scc[j+1] for j in range(0, 2*count, 2)):
        return None, count
    selected = {w for w in range(size) if lit[w] >= 0 and scc[lit[w]] > scc[lit[w]^1]}
    assert len(selected) == (size-len(holes)+simple)//2
    assert not any((2*w+b)%size in selected for w in selected for b in (0,1) if not simple or (2*w+b)%size!=w)
    return selected, count


def affine(n, holes):
    """Stronger condition that the holes themselves are exactly the equal-color arcs."""
    size = 1 << (n-1)
    edges = [[] for _ in range(size)]
    for w in range(2*size):
        u,v = w//2,w%size
        opposite = w not in holes
        edges[u].append((v,opposite))
        edges[v].append((u,opposite))
    vals = {0:0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v,opposite in edges[u]:
            value = vals[u] ^ opposite
            if v in vals and vals[v] != value:
                return False
            if v not in vals:
                vals[v] = value
                stack.append(v)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('order', type=int)
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--simple', action='store_true')
    parser.add_argument('--odd-runs', action='store_true', help='only matching edges with odd initial one and final zero runs')
    parser.add_argument('--pin-all', action='store_true', help='also forbid selecting every such word')
    parser.add_argument('--samples', type=int, default=100)
    args = parser.parse_args()
    n = args.order
    assert n >= 2 and n%2 == 0
    parts, ids = partitions(n)
    mparts = parts
    assert not args.odd_runs or args.simple
    assert not args.pin_all or args.odd_runs
    allowed = set()
    if args.odd_runs:
        for w in range(1 << n):
            bits = format(w, f'0{n}b')
            if (n-len(bits.lstrip('1'))) % 2 and (n-len(bits.rstrip('0'))) % 2:
                allowed.add(w)
    if args.simple:
        # A common hole matching on the nonconstant necklaces.
        constants = {0, (1 << n)-1}
        mparts = [[[w for w in row if w not in constants and (not args.odd_runs or w in allowed)] for row in partition if len(row)>1] for partition in parts]
        ids = [{w:i for i,row in enumerate(partition) for w in row} for partition in mparts]
    rng = Random(0)
    candidates = all_matchings(mparts, ids) if args.all else (sample_matching(mparts, ids, rng) for _ in range(args.samples))
    total = feasible = strict = 0
    hist = {}
    example = None
    for holes in candidates:
        total += 1
        solution, cycles = solve(n, parts, holes, args.simple, allowed if args.pin_all else ())
        good = solution is not None
        old = False if args.simple else affine(n, holes)
        assert not old or good
        hist[cycles] = hist.get(cycles, 0)+1
        feasible += good
        strict += old
        if good and not old and example is None:
            example = sorted(holes)
    stronger = "" if args.simple else f" affine={strict}"
    print(f'n={n} tested={total} compatible={feasible}{stronger} path_and_cycle_counts={sorted(hist.items())}')
    if example is not None and n <= 6:
        print('compatible holes' if args.simple else 'compatible nonaffine holes', example)
