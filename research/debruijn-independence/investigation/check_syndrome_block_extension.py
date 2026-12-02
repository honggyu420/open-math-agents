"""Check the synchronized parity-syndrome construction on complete small families."""
from collections import Counter
from itertools import product

from check_primitive_decoration_obstruction import distance, period, rotate
from check_repeated_fibers import block_colors


def check(p, q, seed):
    blocks = [format(i, f'0{p}b') for i in range(2**p)]
    code = sorted({rotate(seed, j) for j in range(q)})
    assert all(distance(a, b) >= 3 for a in code for b in code if a != b)
    assert all(a.count('1') % 2 == 0 for a in code)
    letters = [[i for i, b in enumerate(blocks) if b.count('1') % 2 == s] for s in range(2)]
    def syndrome(circle, s):
        y = rotate(circle, s)
        return ''.join(str(y[j:j+p].count('1') % 2) for j in range(0, p*q, p))
    even = [''.join(x) for x in product('01', repeat=q) if x.count('1') % 2 == 0]
    near = {y for y in even if min(distance(y, x) for x in code) <= 2}
    valid = []
    columns = []
    for sigma in code:
        shifted = [Counter() for _ in range(p-1)]
        for seq in product(*(letters[int(v)] for v in sigma)):
            circle = ''.join(blocks[j] for j in seq)
            other = [syndrome(circle, s) for s in range(1, p)]
            for counter, s in zip(shifted, other):
                counter[s] += 1
            if not near.isdisjoint(other):
                continue
            valid.append(seq)
            if all(circle[s::p].count('0') >= 3 for s in range(p)):
                columns.append(seq)
        for counter in shifted:
            assert set(counter) == set(even)
            assert len(set(counter.values())) == 1
    words = {}
    selected = set()
    necklaces = 0
    for seq in valid:
        if seq != min(rotate(seq, j) for j in range(q)):
            continue
        necklaces += 1
        e = period(seq)
        circle = ''.join(blocks[j] for j in seq)
        assert period(circle) == p*e
        colors = block_colors(seq, 2**p)
        pattern = [colors[i//p] ^ (i%p%2) for i in range(p*e)]
        for j in range(e):
            if colors[j] == colors[(j+1)%e] == 1:
                pattern[(j+1)*p-1] = 0
        assert sum(pattern) == (p*e-1)//2
        for i, b in enumerate(pattern):
            word = int(rotate(circle, i)[1:], 2)
            assert word not in words
            words[word] = b
            if b:
                selected.add(word)
    mask = 2**(p*q-1)-1
    assert not {0, mask} & selected
    for word in selected:
        head = (2*word) & mask
        assert not {head, head+1} & selected
    print(f'p={p}, q={q}, {len(code)} syndromes: {len(valid)} valid aligned arrays, '
          f'{len(columns)} after the additional column test, '
          f'{necklaces} sharp necklaces, {len(selected)} selected words.')


if __name__ == '__main__':
    check(3, 5, '00000')
    check(3, 7, '0000000')
    check(3, 7, '0010111')
