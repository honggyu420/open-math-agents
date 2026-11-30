"""Check the adaptive obstruction on all small Dyck insertions."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from itertools import product

here = Path(__file__).resolve().parent
spec = spec_from_file_location('gaps', here / 'forest-long-gap-check.py')
gaps = module_from_spec(spec)
spec.loader.exec_module(gaps)
cluster = gaps.cluster


def balanced(word):
    height = 0
    for bit in word:
        height += 1 if bit == '1' else -1
        if height < 0:
            return False
    return height == 0


def choices(word):
    u = int(word, 2)
    length = len(word)
    val, plus = cluster.profile(u, length)
    rev = cluster.reverse_complement(u, length)
    mirror = format(rev, f'0{length}b')
    _, minus = cluster.profile(rev, length)
    result = {val, val ^ (plus or minus)}
    for k in range(0, length+1, 2):
        result.add(val ^ (gaps.plus_flip(word, k) or gaps.plus_flip(mirror, k)))
    return result


def verify(d):
    p, q, a, b, c, x, y = [s.replace('*', d) for s in
        ('11100*101001', '00*101001001', '10111100*101', '10010100*101',
         '0001100*1010', '1100*1010010', '100*10100100')]
    assert [choices(w) for w in (p,q,a,b,c)] == [{0}, {0}, {0}, {0}, {1}]
    for circle, anchor, distance, ends, no in (
        ('00*10100101111', a, 3, {p,x}, 0),
        ('0010010100*101', b, 5, {q,y}, 0),
        ('0001100*101001', c, 3, {x,y}, 1),
    ):
        w = circle.replace('*',d)
        m = len(w)
        us = [(w*2)[i:i+m-2] for i in range(m)]
        j = (us.index(anchor) + distance) % m
        assert {us[j],us[(j+1)%m]} == ends
        assert no == 1 ^ (distance%2) ^ next(iter(choices(anchor)))
        rise = 2*w.count('1')-m
        if rise < 0:
            w = format(cluster.reverse_complement(int(w,2),m),f'0{m}b')
        marks = [i for i in range(m) if cluster.mark_at_start(int((w*2)[i:i+m],2),m)]
        runs = sorted(b-a-1 for a,b in zip(marks, marks[1:]+[marks[0]+m]))
        if rise == 1:
            assert runs == [len(d)+12]
        elif anchor == b:
            assert runs == [2,4,4+len(d)]
        else:
            assert runs == [0,2,8+len(d)]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('max_semilength', type=int, nargs='?', default=5)
    for t in range(parser.parse_args().max_semilength+1):
        words = [d for d in map(''.join,product('01',repeat=2*t)) if balanced(d)]
        for d in words:
            verify(d)
        print(f'order {12+2*t}: verified {len(words)} disjoint obstructions', flush=True)
