"""Exhaust the binary lifts and check the repeated observations directly."""
import argparse
from collections import Counter
from itertools import product


def rotations(word):
    return [word[j:] + word[:j] for j in range(len(word))]


def check(m, k):
    if m < 5 or m % 2 != 1 or not (1 <= k <= (m-1)//2):
        raise ValueError('expected an odd m and k between 1 and (m-1)/2')
    seen = set()
    loss2 = rich2 = 0
    for word in product('01', repeat=m):
        if word in seen:
            continue
        orbit = rotations(word)
        seen.update(orbit)
        z = tuple(s[:2] == ('1', '0') for s in orbit)
        if not any(z):
            continue
        period = len(set(rotations(z)))
        d = len(set(orbit))
        if period == m:
            continue
        def window(j):
            return orbit[j % m][1:]
        def mask(w):
            return tuple(i for i in range(len(w)-1) if w[i:i+2] == ('1', '0'))
        first = z.index(True)
        def copies(j):
            return [window(i) for i in range(j, j+d, period)]
        assert len({(mask(w),w.count('1')) for w in copies(first)}) == 1
        for j in range(m-2):
            rows = copies(first-1-j)
            assert len({(mask(w),w[j:j+2]) for w in rows}) == 1
        loss2 += (d//period-1)//2
        gaps = [j for j in range(period) if z[j]]
        gaps = [b-a for a,b in zip(gaps,gaps[1:]+[gaps[0]+period])]
        def has_run(j):
            return all(gaps[(j+t)%len(gaps)] == 2 for t in range(k))
        if not any(has_run(j) for j in range(len(gaps))):
            continue
        def observe(w):
            hist = tuple(tuple(sorted(Counter(w[i:i+t] for i in range(len(w)-t+1)).items()))
                         for t in range(1,k+1))
            return mask(w), hist, w[:k-1], w[len(w)-k+1:]
        assert any(len({observe(w) for w in copies(j)}) == 1 for j in range(period))
        rich2 += (d//period-1)//2
    print(f'm={m}, lost incidences with weight or a fixed pair: {loss2}; '
          f'certified by {k} consecutive length-two gaps: {rich2}')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders',nargs='*',type=int,default=[9,15])
    parser.add_argument('-k',type=int,default=2)
    args=parser.parse_args()
    for m in args.orders:
        check(m,args.k)
