"""Check the matching and cut formulation by enumerating small examples."""
from itertools import product


def necklace(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def incidence(n):
    edges = {}
    for bits in product("01", repeat=n):
        x = "".join(bits)
        even = str(x.count("1") % 2)
        odd = str(1 - int(even))
        edges[x] = (necklace(x + even), necklace(x + odd))
    return edges


def unmatched(n, simple):
    if not simple:
        return set()
    m = n + 1
    return {"0" * m, "1" * m, necklace("0" * (m - 2) + "11"),
            necklace("1" * (m - 2) + "00")}


def is_matching(edges, omitted, chosen):
    covered = [v for x in chosen for v in edges[x]]
    vertices = {v for pair in edges.values() for v in pair}
    return set(covered) == vertices - omitted and len(set(covered)) == len(covered)


def masks(edges, n, simple):
    vertices = sorted({x[:-1] for x in edges})
    constants = {"0" * (n - 1), "1" * (n - 1)}
    free = [v for v in vertices if v not in (constants if simple else {min(constants)})]
    for values in product((0, 1), repeat=len(free)):
        color = dict.fromkeys(vertices, 0)
        color.update(zip(free, values))
        selected = set()
        same = set()
        for x in edges:
            tail, head = x[:-1], x[1:]
            a = color[tail] ^ (simple and tail in constants)
            b = color[head]
            if a == b:
                same.add(x)
            if (not a and b) or (simple and x in {"0" * n, "1" * n}):
                selected.add(x)
        yield same, selected


def matching_example(edges, omitted, valid):
    by_vertex = {}
    for x, pair in edges.items():
        if any(v in omitted for v in pair):
            continue
        for v in pair:
            by_vertex.setdefault(v, []).append(x)
    def subsets(chosen, remaining):
        if not remaining:
            result = tuple(sorted(chosen))
            return result if result not in valid else None
        v = min(remaining)
        for x in by_vertex[v]:
            endpoints = set(edges[x])
            if endpoints <= remaining:
                result = subsets(chosen + [x], remaining - endpoints)
                if result is not None:
                    return result
        return None
    return subsets([], set(by_vertex))


if __name__ == "__main__":
    n = 4
    edges = incidence(n)
    number = len({v for pair in edges.values() for v in pair})
    for simple in (False, True):
        omitted = unmatched(n, simple)
        target = (1 << (n-1)) - number // 4 + simple
        valid = set()
        for f, selected in masks(edges, n, simple):
            for x in selected:
                for bit in "01":
                    y = x[1:] + bit
                    assert y not in selected or (simple and x == y)
            assert is_matching(edges, omitted, f) == (len(selected) == target)
            if len(selected) == target:
                valid.add(tuple(sorted(f)))
        assert valid
        invalid = matching_example(edges, omitted, valid)
        if invalid is not None:
            assert is_matching(edges, omitted, invalid)
        print("simple" if simple else "looped", "target", target,
              "realizable matchings", len(valid), "unrealizable example", invalid)
