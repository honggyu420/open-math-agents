"""Check the cut-deficit inequalities and the signed cancellations using integer sums."""
import gzip
from math import gcd
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent.parent


def phi(k):
    return sum(gcd(k, a) == 1 for a in range(k))


def verify(n, color):
    m = n+1
    N = 1 << n
    C, U = N//2, N//4
    F = bytearray(color[w % C] == color[w >> 1] for w in range(N))
    size = sum(color[w % C] < color[w >> 1] for w in range(N))
    necklaces = sum(1 << gcd(a, m) for a in range(m))//m
    deficit = (2*N-necklaces)//4 - size
    assert deficit >= 0
    P = sum(F[w % N] and F[w >> 1] for w in range(1, 2*N-1))
    assert P <= 6*deficit

    D = bytearray(U)
    S = Q = 0
    for u in range(U):
        bits = [F[2*u], F[2*u+C], F[2*u+1], F[2*u+C+1]]
        if sum(bits) == 2:
            if bits[0] == bits[-1]:
                D[u] = 1
            else:
                S += 1
        elif sum(bits) == 4:
            Q += 1
    odd = mixed = 0
    for v in range(U//2):
        inputs = D[2*v] + D[2*v+1]
        outputs = D[v] + D[v+U//2]
        odd += (inputs+outputs) % 2
        mixed += inputs == outputs == 1
    assert odd <= S and mixed <= P+2

    parity = bytearray(N)
    for w in range(1, N):
        parity[w] = parity[w >> 1] ^ (w & 1)
    groups = [(3, {0, 1, 2}, phi(m) + (4*phi(m//3) if m%3 == 0 else 0))]
    for g in range(3, m, 2):
        if m%g == 0:
            chunks = [range(3)] + [range(t,t+2) for t in range(3,g,2)]
            holes = {j+g*(i%2) for i, chunk in enumerate(chunks) for j in chunk}
            bound = sum((1 << (h-1))*phi(m//h) for h in range(1,g+1) if g%h == 0)
            groups.append((g,holes,bound))
    for g, holes, bound in groups:
        marks = set(range(m)) - holes
        total = 0
        for i in sorted(holes):
            mask = sum(1 << ((a-i-1)%m) for a in marks)
            total += sum(1-2*parity[w & mask] for w in range(N) if F[w])
            if i == 1:
                core = mask >> 1
                signed = sum(1-2*parity[u & core] for u in range(U) if D[u])
                assert 2*abs(signed) <= odd+2*mixed
        exact = sum((1 << (h-1))*phi(m//h) for h in range(1,m+1) if m%h == 0 and
                    all(sum(j%h == a for j in marks)%2 == 0 for a in range(h)))
        assert exact >= bound
        assert abs(total-exact) <= 2*m*deficit
        assert total <= (g+2)*S+4*Q+2*P+4
        assert bound-4 <= (g+2)*S+4*Q+(2*m+12)*deficit


def run():
    for bits in range(256):
        verify(4, [(bits >> i) & 1 for i in range(8)])
    print('order 4: all 256 colorings', flush=True)
    rng = Random(549232)
    for n in range(6,17,2):
        C = 1 << (n-1)
        packed = gzip.decompress((ROOT/'certificates'/f'fixed-axis-{n}.colors.gz').read_bytes())
        base = bytearray((packed[i//8] >> (i%8)) & 1 for i in range(C))
        verify(n, base)
        for count in [1, 2, 3, min(35, C)]:
            changed = base.copy()
            for v in rng.sample(range(C), count):
                changed[v] ^= 1
            verify(n, changed)
        verify(n, bytearray(rng.randrange(2) for _ in range(C)))
        print(f'order {n}: optimum, four perturbations, random cut', flush=True)


if __name__ == '__main__':
    run()
