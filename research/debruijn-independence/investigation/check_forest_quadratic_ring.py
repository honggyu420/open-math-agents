"""Check the explicit quadratic one-ring repair construction on physical words."""
import argparse
import random


def rotations(z, m):
    mask = (1 << m) - 1
    for _ in range(m):
        yield z
        z = ((z << 1) & mask) | (z >> (m-1))


def count_bits(word):
    return bin(word).count('1')


def verify(m):
    assert m >= 9 and m % 2
    rng = random.Random(m)
    for _ in range(100_000):
        c = rng.getrandbits(m)
        if all(count_bits(c ^ v) > 4 for v in list(rotations(c, m))[1:]):
            break
    else:
        raise ValueError(f'No separated center found at circumference {m}')
    n = m-1
    mask = (1 << n) - 1
    center = [z & mask for z in rotations(c, m)]
    q = (m//3) - (m//3 % 2 == 0)
    k = 2*((m+1)//4)
    lengths = [q + 2*(j < (m-3*q)//2) for j in range(3)]
    x, tails = [], set()
    for length in lengths:
        x.extend(i % 2 for i in range(length))
        tails.add(len(x)-1)

    phases = [tuple(((i-h-1) % m) % 2 for i in range(m)) for h in range(m)]
    block_start = sum(lengths[:lengths.index(q)])
    y = [bit ^ (block_start <= i < block_start+q) for i, bit in enumerate(x)]
    assert tuple(y) in phases
    before, after, all_words, reversal_cost = set(), set(), set(), []
    for j in range(m):
        words = [z & mask for z in rotations(c ^ (1 << (n-j)), m)]
        assert len(set(words)) == m and all_words.isdisjoint(words) and words[j] == center[j]
        all_words.update(words)
        hole = j if j in tails else (j - (k-1 + x[j])) % m
        old = phases[hole]
        assert old[j] == x[j]
        switched = min((v for v in phases if v[j] != old[j]),
                       key=lambda v: sum(a != b for a,b in zip(old,v)))
        price = sum(a != b for a,b in zip(old,switched))
        assert price == (2 if j in tails else k)
        reversal_cost.append(price)
        new = old if x[j] == y[j] else switched
        before.update(w for w,b in zip(words,old) if b)
        after.update(w for w,b in zip(words,new) if b)

    for selected in (before, after):
        for w in selected:
            for z in ((2*w) & mask, (2*w+1) & mask):
                assert w == z or z not in selected
    assert sum(w in before for w in center) == (m-3)//2
    assert sum(w in after for w in center) == (m-1)//2
    lower = min(sum(cost for a,b,cost in zip(x,phase,reversal_cost) if a!=b) for phase in phases)
    upper = len(before ^ after)
    assert lower == upper == k*(q-1)+2
    print(f'circumference {m}, center {c}, minimum changes {upper}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('circumference', nargs='*', type=int, default=[15, 21, 27, 33, 45, 63, 81])
    for circumference in parser.parse_args().circumference:
        verify(circumference)
