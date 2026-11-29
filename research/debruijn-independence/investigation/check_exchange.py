"""Find a closest sharp pair among hybrids of two binary de Bruijn certificates."""
from collections import defaultdict
from pathlib import Path
from itertools import chain
import argparse
import gzip


def bitmap(path):
    read = gzip.open if path.suffix == ".gz" else open
    with read(path, "rb") as stream:
        return stream.read()


def exchange(n, simple, looped):
    size = 1 << n
    mask = size - 1
    assert len(simple) == len(looped) == size // 8
    def bit(data, x):
        return (data[x // 8] >> (x % 8)) & 1
    parent = {x: x for x in range(size) if bit(simple, x) != bit(looped, x)}
    def component(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    # Every vertex in a disagreement run is paired within each nonconstant necklace.
    for parity in (0, 1):
        seen = bytearray(size)
        for x in range(size):
            if seen[x]:
                continue
            v, cycle = x, []
            while not seen[v]:
                seen[v] = 1
                cycle.append(v)
                v = ((2*v) & mask) | ((bin(v).count('1') & 1) ^ parity)
            if len(cycle) == 1 or not any(t in parent for t in cycle):
                continue
            i = next(i for i, t in enumerate(cycle) if t not in parent)
            pending = None
            for t in chain(cycle[i+1:], cycle[:i+1]):
                if t not in parent:
                    assert pending is None
                elif pending is None:
                    pending = t
                else:
                    parent[component(t)] = component(pending)
                    pending = None

    start = component(0)
    assert start == component(mask)
    graph, reverse = defaultdict(set), defaultdict(set)
    for x in parent:
        if not bit(looped, x):
            continue
        for y in ((2*x)&mask, (2*x+1)&mask, x//2, x//2 + size//2):
            if y in parent and bit(simple, y):
                a, b = component(x), component(y)
                if a != b:
                    graph[a].add(b)
                    reverse[b].add(a)

    def reachable(graph):
        visited, pending = {start}, [start]
        while pending:
            for y in graph[pending.pop()]:
                if y not in visited:
                    visited.add(y)
                    pending.append(y)
        return visited

    downstream = reachable(graph)
    same_component = downstream & reachable(reverse)
    s, t = bytearray(simple), bytearray(simple)
    for x in parent:
        c = component(x)
        if c in downstream:
            t[x//8] ^= 1 << (x%8)
            if c not in same_component:
                s[x//8] ^= 1 << (x%8)
    return s, t, len(parent), sum(component(x) in same_component for x in parent)


def check(n, s, t):
    from math import gcd
    size = 1 << n
    necklaces = sum(1 << gcd(i, n+1) for i in range(n+1)) // (n+1)
    def bit(data, x):
        return (data[x//8] >> (x%8)) & 1
    for data, loops in ((s, False), (t, True)):
        assert sum(bin(x).count('1') for x in data) == size//2 - necklaces//4 + int(not loops)
        for x in range(size):
            if bit(data, x):
                for y in ((2*x) % size, (2*x+1) % size):
                    assert not bit(data, y) or (x == y and not loops)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('order', type=int)
    p.add_argument('simple', type=Path)
    p.add_argument('looped', type=Path)
    args = p.parse_args()
    s, t, before, after = exchange(args.order, bitmap(args.simple), bitmap(args.looped))
    check(args.order, s, t)
    print(f'order {args.order}, original distance {before}, minimum hybrid distance {after}')
