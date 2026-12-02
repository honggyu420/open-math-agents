"""Verify primitive sibling masks, distant one-bit windows and the triple count."""
import argparse
from itertools import combinations, product


def rotate(seq, i):
    i %= len(seq)
    return seq[i:] + seq[:i]


def period(seq):
    return next(i for i in range(1, len(seq) + 1) if rotate(seq, i) == seq)


def mask(circle):
    return ''.join('1' if a == '1' and b == '0' else '0'
                   for a, b in zip(circle, rotate(circle, 1)))


def complete(letters, p):
    return ''.join('0' * k + '1' * (p - k) for k in letters)


def sibling(circle, i):
    rooted = rotate(circle, i)
    return mask(str(1 - int(rooted[0])) + rooted[1:])


def sharp(d, hole):
    return tuple((i - hole) % d % 2 for i in range(d))


def distance(a, b):
    return sum(x != y for x, y in zip(a, b))


def check_nine():
    a, c = '001011011', '011011011'
    assert period(a) == 9 and period(c) == 3
    assert rotate(a, 1)[1:] == rotate(c, 1)[1:]
    rows = [(0, (3, 6), '001001000'), (2, (5, 8), '000100101')]
    for base, sites, expected in rows:
        assert period(expected) == 9 and sibling(c, base) == expected
        for i in sites:
            assert sibling(a, i) == expected
            assert distance(rotate(a, i)[1:], rotate(c, base)[1:]) == 1
    for h in range(9):
        for j in range(3):
            va, vc = sharp(9, h), sharp(3, j)
            assert va[1] != vc[1] or any(vc[k] != va[i] for k, sites, _ in rows for i in sites)


def check_radius(p, q):
    m = p * q
    if p == q == 3:
        check_nine()
        return
    ell, s = (p - 1) // 2, (q - 1) // 2
    base = complete([ell + 1] * q, p)
    altered = complete([ell] + [ell + 1] * (q - 1), p)
    sites = [(s + j) * p % m for j in range(3)]
    assert period(base) == p and period(altered) == m
    expected_distances = [(m - 2*p + 1) // 2, (m - 1) // 2, (m - 2*p - 1) // 2]
    assert [min((i-ell) % m, (ell-i) % m) for i in sites] == expected_distances
    root = rotate(base, sites[0])[1:]
    words = [rotate(altered, i)[1:] for i in sites]
    expected = sibling(base, sites[0])
    assert period(expected) == m
    r = min(expected_distances) - 1
    assert r == (m - 1) // 2 - p - 1
    for i, word in zip(sites, words):
        assert rotate(base, i)[1:] == root
        assert distance(root, word) == 1
        assert root[:r] == word[:r] and root[len(root)-r:] == word[len(word)-r:]
        assert sibling(base, i) == sibling(altered, i) == expected
    for w, v in combinations(words, 2):
        assert distance(w, v) == 2 and sum(map(int, w)) == sum(map(int, v))
    for h in range(m):
        assert len({(i-h) % m % 2 for i in sites}) == 2


def check_count(p, q):
    """Enumerate necklaces, all possible sharp phases and every rooted window."""
    m = p * q
    seen, masks = set(), set()
    pairs = triples = necklaces = minimum = 0
    for letters in product(range(1, p), repeat=q):
        if letters != min(rotate(letters, j) for j in range(q)):
            continue
        e = period(letters)
        necklaces += 1
        circle = complete(letters, p)
        assert period(circle) == p * e
        qualifying = [j for j in range(e) if letters[j] >= 2]
        roots = set(qualifying)
        pairs += sum((j+1) % e in roots for j in roots)
        if e > 1:
            triples += sum((j+1) % e in roots and (j+2) % e in roots for j in roots)
        for j in qualifying:
            word = rotate(circle, j*p)[1:]
            assert word not in seen
            seen.add(word)
            masks.add(sibling(circle, j*p))
        counts = [sum((j*p-h) % (p*e) % 2 for j in qualifying) for h in range(p*e)]
        minimum += min(min(counts), len(qualifying) - max(counts))
    expected = (p-2)**3 * (p-1)**(q-3) - (p-2)
    assert triples == expected
    assert pairs == (p-2)**2 * (p-1)**(q-2)
    assert 3*minimum >= triples and 2*minimum >= pairs - necklaces
    assert len(masks) == 1 and period(masks.pop()) == m
    return triples, minimum


def check_tradeoff(d):
    # Enumerate every independent pattern on an odd circle and all possible
    # sets of qualifying sampled positions. It suffices to test a p=3 arc.
    for e in range(3, d+1, 2):
        p = 3
        length = p*e
        for pattern in range(1 << length):
            rotated = (pattern >> 1) | ((pattern & 1) << (length-1))
            if pattern & rotated:
                continue
            loss = (length-1)//2 - bin(pattern).count('1')
            for indices in range(1 << e):
                qualifying = {i for i in range(e) if indices >> i & 1}
                pairs = sum((i+1)%e in qualifying for i in qualifying)
                triples = sum((i+1)%e in qualifying and (i+2)%e in qualifying for i in qualifying)
                count = sum((pattern >> (p*i)) & 1 for i in qualifying)
                exceptions = min(count, len(qualifying) - count)
                assert 3*exceptions + 3*loss >= triples
                assert 2*exceptions + 2*loss >= pairs-1


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radius-limit', type=int, default=501)
    parser.add_argument('--tradeoff-period', type=int, choices=(3, 5), default=5)
    args = parser.parse_args()
    factorizations = 0
    for p in range(3, args.radius_limit//3+1, 2):
        for q in range(3, args.radius_limit//p+1, 2):
            check_radius(p, q)
            factorizations += 1
    print(f'One-bit and radius checks passed for {factorizations} ordered factorizations.')
    for p, q in [(3, 3), (3, 5), (5, 3), (3, 7), (5, 5), (7, 3), (3, 9), (9, 3)]:
        triples, minimum = check_count(p, q)
        print(f'p={p}, q={q}: {triples} qualifying triples, sharp per-necklace minimum {minimum}.')
    check_tradeoff(args.tradeoff_period)
    print('All independent-pattern tradeoff checks passed.')
