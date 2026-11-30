"""Check factors avoiding independent sets and the necklace-orbit cut bound."""

from collections import deque
from math import gcd, isqrt
from random import Random

from check_necklace_holes import partitions


def flow_value(parts, ids, forbidden, left, right, return_labels=False):
    size = len(ids[0])
    offset = len(parts[0])
    source = offset + len(parts[1])
    sink = source + 1
    graph = [[] for _ in range(sink + 1)]

    def add(u, v, capacity):
        graph[u].append([v, len(graph[v]), capacity])
        graph[v].append([u, len(graph[u]) - 1, 0])

    for i, cap in enumerate(left):
        add(source, i, cap)
    for j, cap in enumerate(right):
        add(offset + j, sink, cap)
    labels = {} if return_labels else None
    for w in range(size):
        if w not in forbidden:
            add(ids[0][w], offset + ids[1][w], 1)
            if return_labels:
                labels[w] = graph[ids[0][w]][-1]
    total = 0
    while True:
        level = [-1] * len(graph)
        level[source] = 0
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v, _, cap in graph[u]:
                if cap and level[v] < 0:
                    level[v] = level[u] + 1
                    queue.append(v)
        if level[sink] < 0:
            if return_labels:
                return {w for w, edge in labels.items() if not edge[2]}
            return total
        cursor = [0] * len(graph)

        def push(u, amount):
            if u == sink:
                return amount
            while cursor[u] < len(graph[u]):
                edge = graph[u][cursor[u]]
                v, rev, cap = edge
                if cap and level[v] == level[u] + 1:
                    sent = push(v, min(cap, amount))
                    if sent:
                        edge[2] -= sent
                        graph[v][rev][2] += sent
                        return sent
                cursor[u] += 1
            return 0

        while amount := push(source, size):
            total += amount


def cut_bound(n):
    m = n + 1
    return sum(1 << (gcd(m, j) - 1) for j in range(1, m)) // (2 * m)


def check(n, rng):
    m, size = n + 1, 1 << n
    parts, ids = partitions(n)
    prime = all(m % p for p in range(2, isqrt(m) + 1))
    adjacent = [set() for _ in range(size)]
    for w in range(size):
        for bit in range(2):
            v = (2 * w + bit) % size
            if w != v:
                adjacent[w].add(v)
                adjacent[v].add(w)
    demands = [[(len(cycle) - 1) // 2 for cycle in part] for part in parts]
    target = sum(demands[0])
    assert target == sum(demands[1])
    constants = {0, size - 1}
    one_hot = {1 << j for j in range(0, n, 2)}

    def sets():
        if n == 4:
            for mask in range(1 << size):
                yield {w for w in range(size) if mask & (1 << w)}
            return
        yield one_hot
        yield constants
        for _ in range(4):
            order = list(range(size))
            rng.shuffle(order)
            selected = set()
            for w in order:
                if not adjacent[w] & selected:
                    selected.add(w)
            yield selected

    count = 0
    for selected in sets():
        if any(adjacent[w] & selected for w in selected):
            continue
        count += 1
        possible = flow_value(parts, ids, selected, *demands)
        assert target - possible <= cut_bound(n)
        if prime:
            assert possible == target
            unit = [[1] * len(part) for part in parts]
            assert flow_value(parts, ids, selected - constants, *unit) == len(parts[0])
    if prime:
        larger = [[n // 2 + 1 if len(cycle) > 1 else 0 for cycle in part] for part in parts]
        assert flow_value(parts, ids, one_hot, *larger) < sum(larger[0])
    print(f'n={n} checked={count} maximum guaranteed deficit={cut_bound(n)}')


if __name__ == '__main__':
    random = Random(314)
    for length in (4, 6, 8, 10, 12, 14):
        check(length, random)
    assert [cut_bound(n) for n in (8, 32, 34)] == [0, 31, 5]
