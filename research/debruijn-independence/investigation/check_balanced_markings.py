"""Enumerate balanced markings, round by an integer potential, and verify the cut."""
from argparse import ArgumentParser
from itertools import combinations, product

from check_necklace_holes import partitions


def demands(n, simple):
    parts, _ = partitions(n)
    last = (1 << n) - 1
    return [[(row, max(0, len(row)//2 -
                       (int(0 in row) + int(last in row) if simple else 0)))
             for row in side] for side in parts]


def longest_paths(n, marked, simple):
    size = 1 << (n-1)
    top = size-1
    h = [0]*size
    for _ in range(size):
        changed = False
        for x in range(2*size):
            u, v = x >> 1, x & top
            boundary = int(simple and u in (0, top))
            if simple:
                u = 0 if u == top else u
                v = 0 if v == top else v
            new = h[u] + 2*int(x in marked)-1+boundary
            if h[v] < new:
                h[v] = new
                changed = True
        if not changed:
            if simple:
                h[top] = h[0]
            return h
    return None


def cycle_packing(n, marked, simple):
    """Unit-capacity optimal circulation, independently checked by its dual heights."""
    size = 1 << (n-1)
    top = size-1
    arcs = []
    for x in range(2*size):
        u,v = x >> 1, x & top
        w = 2*int(x in marked)-1+int(simple and u in (0, top))
        arcs.append((0 if simple and u==top else u, 0 if simple and v==top else v, w))
    used = set()
    while True:
        h, pred = [0]*size, [None]*size
        for _ in range(size):
            last = None
            for i,(src,dst,weight) in enumerate(arcs):
                u,v,w = (dst,src,-weight) if i in used else (src,dst,weight)
                if h[u]+w > h[v]:
                    h[v], pred[v], last = h[u]+w, (i,u), v
            if last is None:
                break
        if last is None:
            value = sum(arcs[i][2] for i in used)
            assert value == sum(max(0,w-h[v]+h[u]) for u,v,w in arcs)
            if simple:
                h[top] = h[0]
            return value, h
        for _ in range(size):
            last = pred[last][1]
        v = last
        while True:
            i,v = pred[v]
            used.symmetric_difference_update((i,))
            if v == last:
                break


def rounded(n, h, simple):
    top = (1 << (n-1))-1
    c = [(v-h[0]) % 2 for v in h]
    selected = {w for w in range(2*top+2)
                if not (c[w >> 1] ^ int(simple and w >> 1 in (0, top)))
                and c[w & top]}
    if simple:
        selected.update((0, 2*top+1))
    return selected


def independent(n, selected, simple):
    mask = (1 << n)-1
    return all((v not in selected or simple and v == w)
               for w in selected for v in ((w << 1)&mask, ((w << 1)&mask)+1))


def test(n, simple):
    left, right = demands(n, simple)
    needed = [r for _, r in right]
    right_idx = {x:i for i,(row, _) in enumerate(right) for x in row}
    counts = [0]*len(right)
    total = feasible = adjacent = 0
    cuts, genuine_example = set(), None
    for choices in product(*(combinations(row, r) for row,r in left)):
        marked = {w for group in choices for w in group}
        counts[:] = [0]*len(right)
        for w in marked:
            counts[right_idx[w]] += 1
        if counts != needed:
            continue
        total += 1
        penalty, potential = cycle_packing(n, marked, simple)
        approx = rounded(n, potential, simple)
        assert independent(n, approx, simple)
        assert len(approx) >= len(marked)+2*simple-penalty
        h = longest_paths(n, marked, simple)
        assert (h is None) == (penalty > 0)
        if h is None:
            continue
        feasible += 1
        sol = rounded(n,h,simple)
        assert independent(n,sol,simple)
        for row,r in left+right:
            assert len(sol.intersection(row)) == r + (len(set(row) & {0,(1<<n)-1}) if simple else 0)
        top = (1 << (n-1))-1
        t = [(v-h[0])//2 for v in h]
        for w in range(1 << n):
            nonconstant_cut = int(w in sol and not (simple and w in (0,2*top+1)))
            assert nonconstant_cut == int(w in marked) + t[w >> 1] - t[w & top]
        cuts.add(tuple(sorted(sol)))
        if not independent(n,marked,simple):
            adjacent += 1
            if genuine_example is None:
                genuine_example = (sorted(marked), sorted(sol))
    print(f"n={n}, simple={simple}, balanced={total}, roundable={feasible}, "
          f"roundable with consecutive marks={adjacent}, distinct rounded cuts={len(cuts)}")
    print("first consecutive-mark example (input, rounded):", genuine_example)
    return total, feasible, adjacent


def short_orientation_obstruction():
    ranks = list(map(int, "13023311202030200113111322220323"))
    marked = {w for w in range(64) if ranks[w >> 1] < ranks[w & 31]}
    assert all(ranks[w >> 1] != ranks[w & 31] for w in range(1,63))
    assert all(len(set(row) & marked) == quota for side in demands(6, False)
               for row,quota in side)
    cycle = {int(word*2,2) for word in ("001","010","100")}
    assert len(cycle & marked) == 2 and longest_paths(6, marked, False) is None


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="?", default=4)
    args = parser.parse_args()
    if args.n < 4 or args.n % 2:
        parser.error("use an even order at least 4")
    short_orientation_obstruction()
    tests = [test(args.n, simple) for simple in (False, True)]
    if args.n == 4:
        assert tests == [(114, 32, 30), (64, 22, 16)]
