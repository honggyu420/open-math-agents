"""Construct the physical words, all their shifts and the two shared-word patterns."""

from argparse import ArgumentParser
from collections import Counter


def check(s, g):
    assert s >= 3 and s % 2 == 1 and g >= 7 and g % 2 == 1
    m = 3 * (s - 1) + g
    n = m - 1
    starts = list(range(0, 3*s, 3))
    mutable = [(i + 2) % m for i in starts]
    rows = []
    edges = set()
    label = {}
    for state in range(1 << s):
        circle = [1] * m
        for j, start in enumerate(starts):
            circle[start + 1] = 0
            circle[start + 2] = (state >> j) & 1
        row = []
        for i in range(m):
            w = 0
            for t in range(1, m):
                w = 2*w + circle[(i+t) % m]
            row.append(w)
        for i, w in enumerate(row):
            edges.add((w, row[(i+1) % m]))
        for j, i in enumerate(mutable):
            pair = tuple(sorted((state, state ^ (1 << j))))
            assert label.setdefault(pair, row[i]) == row[i]
        rows.append(row)
    mult = Counter(w for row in rows for w in row)
    shared = {w for w, count in mult.items() if count == 2}
    assert shared == set(label.values()) and max(mult.values()) == 2
    assert len(mult) == (1 << (s-1)) * (2*m-s)
    mask = (1 << n) - 1
    actual = {(w, v) for w in mult for v in ((w << 1) & mask, ((w << 1) & mask) + 1)
              if v in mult}
    assert actual == edges

    def fill(selected_shared):
        selected = set(selected_shared)
        for row in rows:
            for j, a in enumerate(mutable):
                b = mutable[(j+1) % s]
                start = a+1+(row[a] in selected_shared)
                stop = a+(b-a) % m-(row[b] in selected_shared)
                selected.update(row[k % m] for k in range(start, stop, 2))
        assert all(w not in selected or v not in selected for w, v in actual)
        assert all(sum(w in selected for w in row) == n//2 for row in rows)
        return len(selected)

    chosen = {w for (u,v), w in label.items()
              if (u ^ v).bit_length() - 1 in range(0, s-1, 2)}
    optimum = fill(chosen)
    assert optimum == (1 << (s-2)) * (2*m-s-1)
    if s == 3:
        omitted = {(0,1), (0,4), (2,3), (1,3), (5,7), (6,7)}
        for leaf in (5, 6):
            assert [u for u in range(8) if tuple(sorted((u,leaf))) in omitted] == [7]
        assert fill({w for e,w in label.items() if e not in omitted}) == optimum - 2
    return len(mult), optimum


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("s", type=int)
    parser.add_argument("g", type=int)
    args = parser.parse_args()
    count, optimum = check(args.s, args.g)
    print(f"verified {count} physical words, optimum {optimum}")
