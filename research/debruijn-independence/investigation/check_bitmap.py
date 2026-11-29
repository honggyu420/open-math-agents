"""Extract the matching and test affine reconstruction from a published optimum."""
import argparse
import gzip
from pathlib import Path

from matching import incidence, is_matching, unmatched


def check(n, filename, simple):
    data = filename.read_bytes()
    if filename.suffix == ".gz":
        data = gzip.decompress(data)
    edges = incidence(n)
    constants = {"0" * (n-1), "1" * (n-1)}
    selected = {x for x in edges if (data[int(x, 2) // 8] >> (int(x, 2) % 8)) & 1}
    sources = {x[:-1] for x in selected if not (simple and x[:-1] == x[1:])}
    sinks = {x[1:] for x in selected if not (simple and x[:-1] == x[1:])}
    assert not (sources & sinks)
    if simple:
        assert not (constants & (sources | sinks))
    def forced(u):
        return int(simple and u in constants)
    def up(x):
        return ((x[:-1] in sinks) ^ forced(x[:-1])) < (x[1:] in sinks)
    def manual(x):
        return simple and x[:-1] == x[1:]
    assert selected == {x for x in edges if up(x) or manual(x)}
    matching = {x for x in edges
                if not ((x[:-1] in sinks) ^ (x[1:] in sinks) ^ forced(x[:-1]))}
    assert is_matching(edges, unmatched(n, simple), matching)
    def delta(x):
        return 1 ^ (x in matching) ^ forced(x[:-1])
    vertices = {x[:-1] for x in edges}
    root = "0" * (n-1)
    colors = {}
    for v in vertices:
        c, u = 0, root
        for bit in v:
            x = u + bit
            c ^= delta(x)
            u = x[1:]
        colors[v] = c
    assert all(colors[x[:-1]] ^ colors[x[1:]] == delta(x) for x in edges)
    if simple:
        assert not any(colors[v] for v in constants)
    return len(selected), len(matching)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("n", type=int)
    p.add_argument("file", type=Path)
    p.add_argument("--looped", action="store_true")
    args = p.parse_args()
    print(check(args.n, args.file, not args.looped))
