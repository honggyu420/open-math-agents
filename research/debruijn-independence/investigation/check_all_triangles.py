"""Direct binary-window checks for the simultaneous one-odd-gap and triangle theorem."""
from math import comb
from sys import argv

from check_one_gap_extension import context, descents


def color(first, second):
    return int(first[:-1] > second) if first[:-1] != second else int(first[-1])


def side(left, gap, p):
    d = len(gap)-2
    if d != p:
        return int(d > p)
    if len(left) < p-3:
        return 0
    # The two prefixes end at the zero of the first and second marked 10.
    frame = (left+gap)[-(2*p-1):]
    assert len(frame) == 2*p-1
    return 1-color(frame[:p], frame[p:])


def circle_bit(w, marks, p):
    # Omit physical site 0. Its letter is arbitrary in all subsequent expressions.
    m = 3*p
    tape = ('0'+w)*3
    ts = [k+1 for k in marks]
    gaps = [(b-a)%m for a,b in zip(ts,ts[1:]+ts[:1])]
    if gaps == [p,p,p]:
        start = (ts[0]+3)%p
        off = (-start)%p
        next_start = (-off+p)%m
        c = color(tape[next_start:next_start+p],tape[next_start+p:next_start+2*p-1])
        if off == p-1 and c:
            b = next_start+p
            c_next = color(tape[b:b+p],tape[b+p:b+2*p-1])
            if c_next:
                return 0
        return c ^ (off%2)
    if p in gaps:
        k = (gaps.index(p)-1)%3
        t,r = ts[k],gaps[k]
        if r > p:
            hole = t-1  # Both choices agree outside omissions t,t+1.
        else:
            hole = t-2
            if t == 1 and r == p-2:
                T = t+r
                frame = tape[T-p+3:T+p+2]
                return 1-color(frame[:p],frame[p:])
        return ((-hole-1)%m)%2
    starts = [1-int(gaps[(k+1)%3]>p) for k in range(3)]
    k = next(i for i in range(3) if starts[i] == starts[(i+1)%3])
    hole = ts[k]+(1 if starts[k] else 2)
    return ((-hole-1)%m)%2


def membership(w,p):
    marks = descents(w)
    changes = sum((b-a)%2 for a,b in zip(marks,marks[1:]))
    if not changes:
        return marks[0]%2 if marks else (len(w)-len(w.lstrip('0')))%2 == 0
    if changes == 1:
        even_first = marks[0]%2
        left,gap,_ = context(w[1:] if even_first else w[:-1])
        z = side(left,gap,p)
        return z if even_first else 1-z
    if changes == 2 and len(marks) == 3:
        return circle_bit(w,marks,p)
    return 0


def verify(p):
    m = 3*p
    n = m-1
    size = 1<<n
    bits = bytearray(membership(format(x,f'0{n}b'),p) for x in range(size))
    for x,b in enumerate(bits):
        if b:
            for y in ((x*2)%size,(x*2+1)%size):
                assert y==x or not bits[y],(x,y)
    seen = bytearray(size*2)
    classes = [0]*4
    vertices = [1,1]
    maxima = [1,1]
    boundary_misses = 0
    restricted = sum(b for x,b in enumerate(bits) if len(descents(format(x,f'0{n}b')))<=3)
    for x in range(size*2):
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
        if len(marks)==4:
            boundary_misses += 4-sum(bits[orbit[i]%size] + bits[orbit[(i+1)%m]%size] for i in marks)
        if sum(g%2 for g in gaps)==1:
            kind = 0
        elif len(marks)==3:
            kind = 1 if gaps==[p,p,p] else 2 if sorted(gaps)==[p-2,p,p+2] else 3
        else:
            continue
        assert sum(bits[y%size] for y in orbit) == (len(orbit)-1)//2,(p,tape)
        classes[kind] += 1
        parity = tape.count("1")%2
        vertices[parity] += len(orbit)
        maxima[parity] += len(orbit)//2
    A = 2*3**((m-3)//2)
    Q = 8*comb((m+1)//2,5)
    assert all(6*v == 6+3*m*A+m*Q for v in vertices)
    assert all(12*a == 12+3*(m-1)*A+(m-1)*Q-2*(p-1) for a in maxima)
    print(f'p={p} sharp necklaces (one odd gap, equilateral, formerly exceptional, other triangle)={classes}; independent size={sum(bits)} restricted={restricted} boundary misses={boundary_misses}',flush=True)


if __name__ == '__main__':
    for p in map(int,argv[1:] or ('5','7')):
        verify(p)
