"""Check the unbounded-descent, three-parity-change construction directly."""
import argparse


def gaps(m, marks):
    return [(b-a) % m or m for a, b in zip(marks, marks[1:]+marks[:1])]


def leader(m, marks):
    if not marks:
        raise ValueError("the empty mask has a separate boundary rule")
    spacing = gaps(m, marks)
    odd = [i for i, step in enumerate(spacing) if step % 2]
    if len(odd) not in (1, 3):
        raise ValueError("the construction uses one or three odd circular gaps")
    start = (odd[0]+1) % len(marks)
    points = list(marks[start:])+[a+m for a in marks[:start]]
    if len(odd) == 1:
        return next(x % m for x in points if 3*x > 3*points[-1]-2*m)
    block = 0
    scores = [(3*points[0], points[0])]
    for a, b in zip(points, points[1:]):
        block += (b-a) % 2
        scores.append((3*b-block*m, b))
    assert block == 2
    return max(scores)[1] % m


def selector_check(m):
    from descent_search import necklaces
    masks = deletions = 0
    for bits, period in necklaces(m):
        if not bits:
            continue
        marks = tuple(i for i in range(m) if bits >> i & 1)
        if sum(step % 2 for step in gaps(m, marks)) > 3:
            continue
        a = leader(m, marks)
        assert period == m and a in marks
        for offset in range(m):
            rotated = tuple(sorted((x+offset) % m for x in marks))
            assert leader(m, rotated) == (a+offset) % m
        for j in marks:
            if j != a:
                b = leader(m, tuple(x for x in marks if x != j))
                assert (a-j) % m % 2 == (b-j) % m % 2
                deletions += 1
        masks += 1
    return masks, deletions


def member(n, word, simple, cache):
    m = n+1
    marks = tuple(i for i in range(n-1) if word >> (n-2-i) & 3 == 2)
    if not marks:
        return bin(word).count("1") % 2 == (0 if simple else 1)
    if marks in cache:
        return cache[marks]
    if sum((b-a) % 2 for a, b in zip(marks, marks[1:])) > 3:
        cache[marks] = False
        return False
    # Complete the visible marks by leaving the two hidden bonds empty.
    # Site m-1 was omitted. Its two incident bonds have starts m-2 and m-1.
    a = leader(m, marks)
    if len(marks) == 1:
        r = (a-1) % m
    else:
        b = leader(m, tuple(x for x in marks if x != a))
        desired = 1 - ((b-a) % m % 2)
        r = next(r for r in ((a-1) % m, (a+1) % m)
                 if (a-r-1) % m % 2 == desired)
    value = (m-1-r-1) % m % 2
    cache[marks] = bool(value)
    return bool(value)


def size(n, simple):
    from math import comb
    h = n//2
    full = h*3**(h-1)
    if h >= 4:
        # Division at the end also covers h=4, where h-4 is zero.
        full, rem = divmod(3*full + 4*h*comb(h-2, 2)*3**(h-4), 3)
        assert not rem
    boundary = 16*sum((h-6-i)*comb(i+3, 3)*3**i for i in range(h-6))
    return int(simple)+full+boundary


def check(n, graph):
    if n < 2 or n % 2 or (n+1) % 3 == 0:
        raise ValueError("need positive even n with 3 not dividing n+1")
    masks, deletions = selector_check(n+1)
    print(f"n={n}, {masks} rotation classes, {deletions} nonleader deletions", flush=True)
    if not graph:
        return
    cache = {}
    for simple in (True, False):
        selected = {w for w in range(1 << n) if member(n, w, simple, cache)}
        for w in selected:
            for bit in (0, 1):
                other = (2*w+bit) % (1 << n)
                assert other not in selected or (simple and other == w)
        assert len(selected) == size(n, simple), (n, simple, len(selected), size(n, simple))
        print(f"n={n}, simple={simple}, {len(selected)} verified against all shifts", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="+")
    parser.add_argument("--graph", action="store_true", help="also check both complete word graphs")
    args = parser.parse_args()
    for n in args.orders:
        check(n, args.graph)
