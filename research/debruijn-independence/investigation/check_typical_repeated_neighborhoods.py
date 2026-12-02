"""Exhaustive projected sharpness check around the p=3, q=9 descent center."""
from itertools import combinations, product

from check_primitive_decoration_obstruction import complete, period, rotate
from check_repeated_fibers import block_colors


def lifts(m, marks):
    start = (min(marks)+1) % m
    ends = sorted((i-start) % m for i in marks)
    gaps = [i-j for j, i in zip([-1]+ends[:-1], ends)]
    if min(gaps) < 2:
        return
    for ks in product(*(range(1, g) for g in gaps)):
        circle = ''.join('0'*k+'1'*(g-k) for k, g in zip(ks, gaps))
        yield rotate(circle, -start)


def test():
    p, q = 3, 9
    m = p*q
    target = set(range(p-1, m, p))
    words = {}
    sharp_arrays = set()
    total = sharp_count = robust = neighbors = 0
    for changes in (0, 1, 2):
        for flip in combinations(range(m), changes):
            marked = target.symmetric_difference(flip)
            for circle in lifts(m, marked):
                if circle != min(rotate(circle, p*j) for j in range(q)):
                    continue
                total += 1
                alpha = tuple(int(circle[p*j+1]) for j in range(q))
                d = period(alpha)
                e = period(circle)//p
                assert period(circle) == p*e and e % d == 0
                colors = block_colors(alpha, 2)
                values = [colors[i//p] ^ (i%p%2) for i in range(p*e)]
                for j in range(e):
                    if colors[j] == colors[(j+1)%e] == 1:
                        values[(j+1)*p-1] = 0
                equal = sum(b == values[(i+1)%(p*e)] for i, b in enumerate(values))
                assert equal == e//d
                assert sum(values) == (p*e-equal)//2
                if e == d:
                    sharp_count += 1
                    sharp_arrays.update(rotate(circle, p*j) for j in range(e))
                for i, b in enumerate(values):
                    word = int(rotate(circle, i)[1:], 2)
                    assert words.setdefault(word, b) == b
    chosen = {w for w, b in words.items() if b}
    mask = 2**(m-1)-1
    for w in chosen:
        head = 2*w & mask
        assert not {head, head+1} & chosen
    shorter = [x for x in product([1,2], repeat=q) if period(x) < q]
    for ks in product([1,2], repeat=q):
        circle = complete(ks, p)
        assert circle in sharp_arrays
        if min(sum(a != b for a, b in zip(ks, c)) for c in shorter) <= 1:
            continue
        robust += 1
        for i in range(m):
            changed = circle[:i] + ('0' if circle[i] == '1' else '1') + circle[i+1:]
            assert changed in sharp_arrays
            neighbors += 1
    print(f'p={p}, q={q}: {sharp_count} sharp necklaces among {total} touched, '
          f'{robust} robust centers, {neighbors} single-bit perturbations sharp, '
          f'{len(chosen)} mutually independent selected words.')


def test_separation():
    for p, r, m in ((3,5,45), (3,9,27), (5,9,45), (3,7,63), (5,5,25)):
        left = [''.join(a)*(m//p) for a in product('01', repeat=p)]
        right = [''.join(a)*(m//r) for a in product('01', repeat=r)]
        lower = min(m//p, m//r)
        assert min(sum(a != b for a, b in zip(x,y)) for x in left for y in right if x != y) >= lower


if __name__ == '__main__':
    test_separation()
    test()
