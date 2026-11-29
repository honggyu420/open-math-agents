"""Replay the four-run induction using only overlap words and sharp odd cycles.

    python3 investigation/check_universal_transfer.py 4 8 16 32 64
"""
import argparse


A, B, C = '00', '01', '11'


def rc(word):
    return word[::-1].translate(str.maketrans('01', '10'))


def neighbor(x, y):
    return x != y and (x[1:] == y[:-1] or x[:-1] == y[1:])


def base(word):
    pairs = [word[i:i+2] for i in range(0, len(word), 2)]
    if any(pair not in (A, B, C) for pair in pairs):
        return False
    if C not in pairs and pairs.count(B) >= 2:
        return True
    if pairs.count(B) != 1:
        return False
    i = pairs.index(B)
    exception = all(p == A for p in pairs[:i]) and all(p == C for p in pairs[i+1:])
    return not exception and (i == 0 or (C not in pairs and i < len(pairs)-1))


def check(n):
    if n < 4 or n % 2:
        raise ValueError('expected even n >= 4')
    h, m = n // 2, n + 1
    # Each bit of a mask is one possible location of the unique cycle defect.
    masks = [sum(1 << shift for shift in range(m) if (j-shift) % m % 2 == 1)
             for j in range(m)]
    full_mask = (1 << m) - 1
    selected = set()

    def get_circle(p, q, s, j):
        raw = '0'*(2*q) + '1'*(2*s+1) + '0'*(2*p+1) + '1'*(2*j+1)
        assert len(raw) == m
        words = [raw[i+1:] + raw[:i] for i in range(m)]
        assert len(set(words)) == m
        return words

    def force(words, endpoints, indices):
        possible = full_mask
        for i, value in endpoints:
            possible &= masks[i] if value else full_mask ^ masks[i]
        assert possible
        for i in indices:
            assert not possible & ~masks[i]
            selected.add(words[i])

    def excluded(word, via):
        assert via in selected and neighbor(word, via)

    circles = 0
    for k in range(h-1):
        q = h-1-k
        # Stage one must finish for every p,j at this k before stage two.
        for p in range(k+1):
            j = k-p
            words = get_circle(p, q, 0, j)
            u = 2*q
            if p == 0 or j == 0:
                assert base(words[u])
                selected.add(words[u])
                if j == 0:
                    assert base(words[0])
                    selected.add(words[0])
            else:
                excluded(words[-1], A*q+B+A*p+B+C*(j-1))
                excluded(words[u+1], A*(p-1)+B+C*j+A*q+C)
                force(words, [(-1,0),(u+1,0)], [0,u])

        for q in range(1,h-k):
            s=h-1-k-q
            for p in range(k+1):
                j=k-p
                words=get_circle(p,q,s,j)
                first,last=2*q,2*q+2*s
                via=C*(s+1)+A*p+B+C*j+A*(q-1)
                if q == 1:
                    assert rc(via) in selected
                    # A universal selection proved for J(S) transfers back to S.
                    selected.add(via)
                excluded(words[first-1],via)
                if p>0:
                    excluded(words[last+1],A*(p-1)+B+C*j+A*q+C*(s+1))
                    right=(last+1,0)
                else:
                    assert base(words[last])
                    right=(last,1)
                force(words,[(first-1,0),right],range(first,last+1,2))
                circles+=1

    for ell in range(2,h+1):
        j=h-ell
        assert A*(ell-2)+B+C*j+A in selected
    return circles


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders',nargs='+',type=int)
    for order in parser.parse_args().orders:
        print(f'n={order}: checked {check(order)} four-run circles and every rail test')
