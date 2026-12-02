"""Check simultaneous sharpness of one-odd-gap circles and all equilateral triples."""
from itertools import product
from sys import argv


def descents(w):
    return [i for i in range(len(w)-1) if w[i:i+2] == '10']


def context(v):
    marks = descents(v)
    (first,) = [a for a,b in zip(marks,marks[1:]) if (b-a)%2]
    last = marks[marks.index(first)+1]
    assert first%2 == 0 and last%2 == 1
    return v[:first], v[first:last+2], v[last+2:]


def verify(p):
    assert p >= 5 and p%2
    m = 3*p
    n = m-1
    size = 1 << n
    pins = {}
    high = set()
    all_equilateral = set()
    for lengths in product(range(1,p),repeat=3):
        # A gap following its initial descent consists of zeroes followed by ones.
        seq = ''.join('0'*a+'1'*(p-a) for a in lengths)
        # Descents end at each block's first zero. Start the new tape at two bits before it.
        tape = seq[-2:]+seq[:-2]
        blocks = [tape[i:i+p] for i in range(0,m,p)]
        colors = []
        for i in range(3):
            a,b = blocks[(i+1)%3],blocks[(i+2)%3]
            colors.append(int(a[:-1] > b[:-1]) if a[:-1] != b[:-1] else int(a[-1]))
        score = 0
        for i in range(m):
            j,off = divmod(i,p)
            bit = colors[j] ^ (off%2)
            if off == p-1 and colors[j] == colors[(j+1)%3] == 1:
                bit = 0
            w = (tape+tape)[i+1:i+1+n]
            score += bit
            if off in (1,2):
                v = w[:-1] if off == 1 else w[1:]
                value = 1-bit if off == 1 else bit
                assert pins.setdefault(context(v),value) == value
            elif bit:
                high.add(int(w,2))
        period = p if len(set(lengths)) == 1 else m
        assert 2*score == m - m//period
        all_equilateral.add(min(tape[i:]+tape[:i] for i in range(m)))
    # For a prescribed one, index its needed suffix of left padding and prefix of right padding.
    by_gap = {}
    for (left,gap,right), val in pins.items():
        if val:
            by_gap.setdefault(gap,{}).setdefault(len(left),set()).add((left,right))

    def extension(left,gap,right):
        d = len(gap)-2
        if d != p:
            return int(d > p)
        if len(left)+1 > p:
            return 1
        if len(left)+1 < p-2:
            return 0
        for length, pairs in by_gap.get(gap,{}).items():
            if length <= len(left):
                # Future right padding extends the old one. Only two pin layers occur.
                suffix = left[len(left)-length:]
                if any(a==suffix and b.startswith(right) for a,b in pairs):
                    return 1
        return 0

    assert all(extension(*key) == val for key,val in pins.items())
    patterns = {}
    for a in range(3,m,2):
        for b in range(3,m-a,2):
            c = m-a-b
            gs = (a,b,c)
            if c < 3 or max(gs)==min(gs) or sorted(gs)==[p-2,p,p+2]:
                continue
            first = []
            for j in range(3):
                r,d = gs[j],gs[(j+1)%3]
                first.append(1-int(d>p if d!=p else r>p))
            pattern = []
            for j,g in enumerate(gs):
                val = first[j]
                defect = (1 if val else 2) if val==first[(j+1)%3] else g
                for off in range(g):
                    pattern.append(val)
                    if off!=defect:
                        val ^= 1
                assert val == first[(j+1)%3]
            assert sum(pattern)==m//2
            patterns[gs]=pattern
    bits = bytearray(size)
    for x in range(size):
        w = format(x,f'0{n}b')
        marks = descents(w)
        changes = sum((b-a)%2 for a,b in zip(marks,marks[1:]))
        if not changes:
            bits[x] = marks[0]%2 if marks else (n-len(w.lstrip('0')))%2 == 0
        elif changes == 1:
            bits[x] = extension(*context(w[1:])) if marks[0]%2 else 1-extension(*context(w[:-1]))
        else:
            bits[x] = x in high
            if changes == 2 and len(marks)==3:
                a,b,c = marks
                shape = b-a,c-b,m-c+a
                if shape in patterns:
                    bits[x] = patterns[shape][(-1-a)%m]
    for x in range(size):
        if bits[x]:
            for y in ((2*x)%size,(2*x+1)%size):
                assert y == x or not bits[y]
    seen = bytearray(2*size)
    checked = [0,0,0]
    for x in range(2*size):
        if seen[x]:
            continue
        orbit = []
        y = x
        while not seen[y]:
            seen[y] = 1
            orbit.append(y)
            y = (2*y)%(2*size)+(y>>n)
        if len(orbit)==1:
            continue
        tape = format(x,f'0{m}b')
        marks = descents(tape+tape[:1])
        gaps = [(b-a)%m or m for a,b in zip(marks,marks[1:]+marks[:1])]
        if sum(g%2 for g in gaps) == 1:
            kind = 0
        elif gaps == [p,p,p]:
            kind = 1
        elif tuple(gaps) in patterns:
            kind = 2
        else:
            continue
        assert sum(bits[y%size] for y in orbit) == (len(orbit)-1)//2
        checked[kind] += 1
    assert checked[1] == len(all_equilateral) == ((p-1)**3+2*(p-1))//3
    print(f'p={p} one-odd-gap necklaces={checked[0]} equilateral necklaces={checked[1]} other triangle necklaces={checked[2]} independent size={sum(bits)}',flush=True)


if __name__ == '__main__':
    for p in map(int,argv[1:] or ('5','7')):
        verify(p)
