"""Build and test the two-ring cubic repair examples on physical shifts."""
import argparse
import random

from check_forest_quadratic_ring import count_bits, rotations


def verify(m):
    assert m >= 21 and m % 2
    rng = random.Random(23*m)
    for _ in range(100_000):
        c = rng.getrandbits(m)
        if all(count_bits(c ^ z)>6 for z in list(rotations(c,m))[1:]):
            break
    else:
        raise ValueError(f'No separated center found at circumference {m}')
    n = m-1
    mask = (1 << n) - 1
    phases = [sum((((i-h-1) % m) % 2) << i for i in range(m)) for h in range(m)]
    distances = [[count_bits(v ^ z) for z in phases] for v in phases]
    reversal = [[min(distances[h][g] for g in range(m) if ((phases[g]^phases[h]) >> i) & 1)
                 for i in range(m)] for h in range(m)]
    q = m//3 - (m//3 % 2 == 0)
    k = 2*((m+1)//4)
    block_lengths = [q+2*(i < (m-3*q)//2) for i in range(3)]
    old_root = []
    tails = set()
    for length in block_lengths:
        old_root.extend(i%2 for i in range(length))
        tails.add(len(old_root)-1)
    start = sum(block_lengths[:block_lengths.index(q)])
    new_root = [b ^ (start <= j < start+q) for j,b in enumerate(old_root)]
    old_one, new_one, guards = [], [], set()
    before, after = set(), set()

    def aligned_words(z):
        return [v & mask for v in rotations(z,m)]

    def include(collection, words, trace):
        collection.update(w for i,w in enumerate(words) if (trace >> i) & 1)

    for j in range(m):
        old = j if j in tails else (j-(k-1+old_root[j])) % m
        new = min((g for g in range(m) if ((phases[g]>>j) & 1)==new_root[j]),
                  key=lambda g: distances[old][g])
        old_one.append(old)
        new_one.append(new)
        for h in (old,new):
            for u in (h,(h+1)%m):
                if u != j:
                    guards.add(tuple(sorted((j,u))))
        words = aligned_words(c ^ (1 << (n-j)))
        include(before,words,phases[old])
        include(after,words,phases[new])

    rates = [[0]*m for _ in range(m)]
    assigned = 0
    for j in range(m):
        for u in range(j+1,m):
            if min(u-j,m-u+j)<(m+7)//8 or (j,u) in guards:
                continue
            assigned += 1
            words = aligned_words(c ^ (1 << (n-j)) ^ (1 << (n-u)))
            for ones, result in ((old_one,before),(new_one,after)):
                bx = (phases[ones[u]] >> j) & 1
                by = (phases[ones[j]] >> u) & 1
                choices = [h for h in range(m) if ((phases[h]>>j)&1)==bx and ((phases[h]>>u)&1)==by]
                assert choices
                h = max(choices,key=lambda g:min(reversal[g][j],reversal[g][u]))
                include(result,words,phases[h])
                if result is before:
                    rates[j][u] = reversal[h][u]
                    rates[u][j] = reversal[h][j]

    center = aligned_words(c)
    assert [int(w in before) for w in center] == old_root
    assert [int(w in after) for w in center] == new_root
    for selected in (before,after):
        for w in selected:
            for z in ((2*w)&mask,(2*w+1)&mask):
                assert w == z or z not in selected

    # Each ordered charge uses its opposite pin on the pair circle. Two demands on
    # one pair circle together cost at least half their summed individual minima.
    first_cost = []
    for j,h in enumerate(old_one):
        prices = []
        for g in range(m):
            dy = phases[h] ^ phases[g]
            if (dy >> j)&1:
                prices.append(sum(cost for u,cost in enumerate(rates[j]) if (dy>>u)&1))
        first_cost.append(min(prices))
    old = sum(b<<i for i,b in enumerate(old_root))
    lower = min((sum(v for j,v in enumerate(first_cost) if ((phase^old)>>j)&1)+1)//2
                for phase in phases)
    distance = len(before ^ after)
    assert lower <= distance
    print(f'circumference {m}, {assigned} prescribed pair circles, '
          f'minimum changes between {lower:,} and {distance:,}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('circumference',nargs='*',type=int,default=[27,33,45,63,81])
    for circumference in parser.parse_args().circumference:
        verify(circumference)
