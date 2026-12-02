"""Integer replay of the local switch theorem on the packed sharp colorings."""
import argparse
import gzip
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def totient(m):
    return sum(gcd(i, m) == 1 for i in range(m))


def verify(n):
    m = n + 1
    d = n - 2
    N = 1 << n
    C = N // 2
    U = C // 2
    packed = gzip.decompress((ROOT / 'certificates' / f'fixed-axis-{n}.colors.gz').read_bytes())
    color = bytearray((packed[w // 8] >> (w % 8)) & 1 for w in range(C))
    F = bytearray(color[w % C] == color[w >> 1] for w in range(N))
    selected = bytearray(color[w % C] < color[w >> 1] for w in range(N))
    necklaces = sum(1 << gcd(i, m) for i in range(m)) // m
    size = sum(selected)
    assert 4 * size == 2 * N - necklaces
    D = bytearray(U)
    stars = full = 0
    for u in range(U):
        labels = [2*u, 2*u + C, 2*u+1, 2*u + C+1]
        bits = [F[w] for w in labels]
        hits = sum(bits)
        assert hits in (0, 2, 4)
        if hits == 2:
            if bits[0] == bits[3]:
                D[u] = 1
            else:
                stars += 1
        full += hits == 4
    odd = sum((D[v] + D[v + U//2] + D[2*v] + D[2*v+1]) % 2 for v in range(U//2))
    dist = 0
    assert D[0] == D[-1] == 1
    for v in range(U//4):
        hits = sum(D[2*v + a + b*U//2] for a in (0, 1) for b in (0, 1))
        dist += hits-1 if v in (0, U//4-1) else min(hits, 4-hits)
    assert dist <= odd <= stars
    parity = bytearray(N)
    for w in range(1, N):
        parity[w] = parity[w >> 1] ^ (w & 1)
    trace = []
    for j in (0, 1, 2):
        mask = (U-1) << j
        trace.append(sum(1-2*parity[w & mask] for w in range(N) if F[w]))
    target = totient(m) + (4*totient(m//3) if m%3 == 0 else 0)
    assert sum(trace) == target
    assert abs(trace[0]+trace[2]) <= 2*stars
    assert abs(trace[1]-4) <= 2*dist + 2*stars + 4*full
    assert target-4 <= 6*stars + 4*full

    for g in range(3, m, 2):
        if m % g:
            continue
        chunks = [list(range(3))] + [[j, j+1] for j in range(3, g, 2)]
        holes = {j + g*(i%2) for i, chunk in enumerate(chunks) for j in chunk}
        support = set(range(m)) - holes
        values = []
        for omitted in sorted(holes):
            mask = sum(1 << ((j-omitted-1) % m) for j in support)
            values.append(sum(1-2*parity[w & mask] for w in range(N) if F[w]))
        total = sum(values)
        exact = 0
        for h in range(1, m+1):
            if m%h == 0 and all(sum(j%h == r for j in support)%2 == 0 for r in range(h)):
                exact += (1 << (h-1))*totient(m//h)
        bound = sum((1 << (h-1))*totient(m//h) for h in range(1, g+1) if g%h == 0)
        assert total == exact and total >= bound
        assert abs(values[1]-4) <= 2*dist + 2*stars + 4*full
        assert abs(total-values[1]) <= (g-1)*stars
        assert bound-4 <= (g+3)*stars + 4*full

    def neighbors(w):
        return [w >> 1, (w >> 1) + C, (2*w) % N, (2*w+1) % N]

    def check_independent(bits):
        assert all(not bits[w] or all(y == w or not bits[y] for y in neighbors(w)) for w in range(N))

    rail = [((1 << t)-1) << (n-t) for t in range(n+1)]
    protected = set(rail)
    for w in rail:
        protected.update(neighbors(w))
    protected_contexts = {v for w in protected for v in (w%C, w>>1)}
    good = []
    productive = reverse = 0
    for v in range(1, C-1):
        incoming = [(2*v)%C, (2*v+1)%C]
        outgoing = [v>>1, (v>>1)+U]
        if all(color[x] == 0 for x in incoming) and all(color[x] == 1 for x in outgoing):
            productive += 1
            if v not in protected_contexts:
                good.append(v)
        elif all(color[x] == 1 for x in incoming) and all(color[x] == 0 for x in outgoing):
            reverse += 1
    assert productive + reverse == stars + 4*full
    pivots = good
    affected = set()
    for v in pivots:
        incident = (v, v+C, 2*v, 2*v+1)
        assert not affected.intersection(incident)
        assert not protected.intersection(incident)
        assert sum(selected[w] for w in incident) == 2
        affected.update(incident)
    for w in rail:
        selected[w] ^= 1
    assert sum(selected) == size + 1
    check_independent(selected)
    for w in affected:
        selected[w] ^= 1
    assert sum(selected) == size + 1
    check_independent(selected)
    print(n, stars, full, odd, dist, trace, productive, reverse, len(pivots), flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('orders', nargs='*', type=int, default=list(range(6, 21, 2)))
    for n in p.parse_args().orders:
        verify(n)
