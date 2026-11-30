"""Check connectedness, strict physical Hall, and maximum short-orbit repair."""

from random import Random

from check_avoiding_factors import flow_value
from check_necklace_holes import partitions


def reach(graph, start):
    seen = {start}
    todo = [start]
    while todo:
        for v in graph[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen


def physical(n, forbidden, check_strict):
    m = n + 1
    size = 1 << m
    graph = [[] for _ in range(size)]
    wordmask = (1 << n) - 1
    for x in range(size):
        for i in range(m):
            y = x ^ (1 << i)
            if x < y:
                label = ((x >> (i + 1)) | (x << (m - i - 1))) & wordmask
                if label not in forbidden:
                    graph[x].append(y)
                    graph[y].append(x)
    assert len(reach(graph, 0)) == size
    if not check_strict:
        return
    # Contract one surviving perfect matching. Strict Hall is equivalent to
    # strong connectivity of the resulting directed alternating graph.
    match = {}
    for base in range(0, size, 4):
        direction = 1 if base ^ 1 in graph[base] and base ^ 3 in graph[base ^ 2] else 2
        for x in range(base, base + 4):
            match[x] = x ^ direction
            assert match[x] in graph[x]
    evens = [x for x in range(size) if bin(x).count('1') % 2 == 0]
    directed = {x: [match[y] for y in graph[x]] for x in evens}
    reversed_edges = {x: [] for x in evens}
    for x in evens:
        for y in directed[x]:
            reversed_edges[y].append(x)
    assert len(reach(directed, 0)) == len(reach(reversed_edges, 0)) == len(evens)


def short_test(n, parts, ids, forbidden):
    short = [{i for i, cycle in enumerate(side) if len(cycle) < n + 1} for side in parts]
    demands = [[(len(cycle) - 1) // 2 for cycle in side] for side in parts]
    chosen = flow_value(parts, ids, forbidden, *demands, return_labels=True)
    size = len(chosen)
    for side in range(2):
        for i, cycle in enumerate(parts[side]):
            opposite = [ids[1 - side][w] in short[1 - side] for w in cycle]
            assert sum(opposite) <= (0 if i in short[side] else 1)
        for i in short[side]:
            cycle = set(parts[side][i])
            while len(chosen & cycle) < demands[side][i]:
                w = next(iter(cycle - forbidden - chosen))
                j = ids[1 - side][w]
                assert j not in short[1 - side]
                other = chosen.intersection(parts[1 - side][j])
                assert len(other) == demands[1 - side][j]
                w2 = next(iter(other))
                assert ids[side][w2] not in short[side]
                chosen.remove(w2)
                chosen.add(w)
    assert len(chosen) == size and chosen.isdisjoint(forbidden)
    for side in range(2):
        for i, cycle in enumerate(parts[side]):
            degree = len(chosen.intersection(cycle))
            assert degree <= demands[side][i]
            assert i not in short[side] or degree == demands[side][i]


def check(n, rng):
    size = 1 << n
    neighbors = [set() for _ in range(size)]
    for w in range(size):
        for v in (2 * w % size, (2 * w + 1) % size):
            if v != w:
                neighbors[w].add(v)
                neighbors[v].add(w)
    if n == 4:
        candidates = ({w for w in range(size) if (mask >> w) & 1} for mask in range(1 << size))
    else:
        candidates = [set()]
        for _ in range(2):
            order = list(range(size))
            rng.shuffle(order)
            chosen = set()
            for w in order:
                if chosen.isdisjoint(neighbors[w]):
                    chosen.add(w)
            candidates.append(chosen)
    checked = 0
    parts, ids = partitions(n)
    for simple in candidates:
        if any(simple & neighbors[w] for w in simple):
            continue
        forbidden = simple - {0, size - 1}
        physical(n, forbidden, n <= 8)
        if n > 4:
            short_test(n, parts, ids, forbidden)
        checked += 1
    print(f'n={n} independent sets checked={checked}')


if __name__ == '__main__':
    rng = Random(314)
    for length in (4, 8, 14):
        check(length, rng)
