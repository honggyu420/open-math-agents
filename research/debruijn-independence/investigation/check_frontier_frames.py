"""Test recovery of a common block frame from two missing binary symbols."""
from functools import lru_cache
from math import gcd

from check_repeated_fibers import block_colors


@lru_cache(maxsize=None)
def marked_boundary(mask):
    if not any(mask):
        return None
    rotations = [mask[i:] + mask[:i] for i in range(len(mask))]
    if len(set(rotations)) < len(mask):
        return None
    least = min(rotations)
    return (rotations.index(least) + least.index(1)) % len(mask)


def verify_small(p, q):
    m = p*q
    choices = {}
    eligible = sharp = 0
    for raw in range(1 << m):
        bits = tuple(int(b) for b in f'{raw:0{m}b}')
        desc = tuple(bits[i] > bits[(i+1) % m] for i in range(m))
        counts = [sum(desc[j::p]) for j in range(p)]
        full = tuple(c == q for c in counts)
        strong = tuple(c >= q-1 for c in counts)
        weak = [j for j, c in enumerate(counts) if c == q-1]
        boundary = marked_boundary(strong)
        if boundary is None or not full[boundary]:
            continue
        removed = [(i,) for i in weak]
        removed += [(i,(i+2)%p) for i in weak if (i+2)%p in weak]
        formula = all(marked_boundary(tuple(b and j not in lost for j,b in enumerate(strong)))
                      == boundary for lost in removed)
        direct = True
        for i in range(m):
            observed = counts.copy()
            for j in (i-1,i,i+1):
                if desc[j % m]:
                    observed[j % p] -= 1
            if marked_boundary(tuple(v >= q-1 for v in observed)) != boundary:
                direct = False
        assert direct == formula
        if not direct:
            continue
        eligible += 1
        start = (boundary+1) % p
        word = bits[start:] + bits[:start]
        blocks = [word[i:i+p] for i in range(0,m,p)]
        ranks = []
        for block in blocks:
            assert (block[0],block[-1]) == (0,1)
            value = 0
            for b in block[1:-1]:
                value = 2*value + 1-b
            ranks.append(value)
        colors = block_colors(tuple(ranks), 1 << (p-2))
        values = []
        for i in range(m):
            j,t = divmod(i,p)
            bit = (colors[j] ^ (t%2)) and not (t == p-1 and colors[(j+1)%q])
            window = word[i+1:] + word[:i]
            assert choices.setdefault(window,bit) == bit
            values.append(bit)
        period = next(d for d in range(1,m+1)
                      if m%d == 0 and word == word[:d]*(m//d))
        assert sum(values[:period]) == (period-1)//2
        if bits == min(bits[i:] + bits[:i] for i in range(period)):
            sharp += 1
    for word, bit in choices.items():
        if bit:
            assert all(not choices.get(word[1:] + (last,)) for last in (0,1))
    print(f'p={p}, q={q}: {eligible} rooted circles, {sharp} sharp necklaces, '
          f'{sum(choices.values())} of {len(choices)} words selected')


def rigid_count(p,q):
    # State j is the column of q binary symbols. The last column joins
    # a one-step cyclic rotation of the first column in the single circle.
    base = 1 << q
    def paths(allow_full):
        total = 0
        for start in range(base):
            row = [int(j == start) for j in range(base)]
            for _ in range(p):
                row = [sum(row[i] for i in range(base)
                           if bin(i & ~j).count('1') < q-1 or (allow_full and i & ~j == base-1))
                       for j in range(base)]
            total += row[(start>>1) | ((start&1) << (q-1))]
        return total
    return paths(True)-paths(False)


if __name__ == '__main__':
    for p,q in [(3,3),(5,3),(3,5)]:
        verify_small(p,q)
    states = rigid_count(11,3)
    periodic = (1 << 11)-2
    necklaces = (states-periodic)//33 + periodic//11
    assert (states, necklaces) == (313707240,9506404)
    print(f'p=11, q=3, no vulnerable columns: {states} rooted circles, {necklaces} necklaces')
