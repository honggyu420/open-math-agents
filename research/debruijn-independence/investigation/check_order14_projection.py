"""Test the revised weight-three data on subcircles of a nine-one order-14 example."""
from itertools import combinations
from check_five_boundary import construct


def check():
    n, m = 14, 15
    marks = (*range(8), 12)
    boundary, _ = construct(n, cover_triples=True)
    known = {x: int(x in boundary) for x in range(1 << n) if bin(x).count("1") == 3}
    for weight in range(4, 10):
        for support in combinations(marks, weight):
            word = ''.join('1' if t in support else '0' for t in range(m))
            rotations = [word[i:] + word[:i] for i in range(m)]
            period = len(set(rotations))
            windows = [int(w[1:], 2) for w in rotations]
            # Each rotation starts at the omitted position.
            patterns = [
                [(i - r) % period % 2 for i in range(m)] for r in range(period)
            ]
            remaining = [p for p in patterns if all(
                windows[i] not in known or known[windows[i]] == p[i] for i in support)]
            if not remaining:
                print('Contradiction at weight', weight, 'on the circle', word)
                return
            for i in marks:
                if i not in support and all(p[i] == remaining[0][i] for p in remaining):
                    value = remaining[0][i]
                    if windows[i] in known:
                        assert known[windows[i]] == value
                    known[windows[i]] = value
    raise RuntimeError('no contradiction found')


if __name__ == '__main__':
    check()
