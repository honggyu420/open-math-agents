"""Exhaust the composite three-block construction with nonresonant physical marks."""
from sys import argv

from check_all_triangles import side, circle_bit
from check_one_gap_extension import descents, context
from check_prime_selector_three_runs import leader


def mirror(w):
    return w[::-1].translate(str.maketrans('01','10'))


def nonresonant(marks,p):
    return len({i%p for i in marks})==len(marks)


def low_side(w,p):
    left,gap,right = context(w)
    d = len(gap)-2
    extent = descents(w)[-1]-len(left)
    if extent == p and d == p:
        return 1-side(mirror(right),mirror(gap),p)
    return int(extent<=p)


def member(w,p,cache):
    marks = tuple(descents(w))
    changes = sum((b-a)%2 for a,b in zip(marks,marks[1:]))
    if not changes:
        return marks[0]%2 if marks else (len(w)-len(w.lstrip('0')))%2 == 0
    if changes==1:
        if marks[0]%2:
            return low_side(w[1:],p)
        return 1-low_side(w[:-1],p)
    if changes>3:
        return 0
    if not nonresonant(marks,p):
        if changes==2 and len(marks)==3:
            v = mirror(w)
            return circle_bit(v,descents(v),p)
        return 0
    if marks not in cache:
        m = 3*p
        a = leader(m,marks)
        b = leader(m,tuple(k for k in marks if k!=a))
        desired = 1-(b-a)%m%2
        r = next(x for x in (a-1,a+1) if (a-x-1)%m%2==desired)
        cache[marks]=(m-r-2)%m%2
    return cache[marks]


def verify(p):
    m = 3*p
    n = m-1
    size = 1<<n
    cache = {}
    bits = bytearray(member(format(x,f'0{n}b'),p,cache) for x in range(size))
    for x,b in enumerate(bits):
        if b:
            for y in ((2*x)%size,(2*x+1)%size):
                assert y==x or not bits[y],(format(x,f'0{n}b'),format(y,f'0{n}b'))
    seen = bytearray(2*size)
    counts = [0,0,0]
    maximum = [1,1]
    domain = [1,1]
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
        odd = sum(((b-a)%m or m)%2 for a,b in zip(marks,marks[1:]+marks[:1]))
        if odd == 1:
            kind = 0
        elif len(marks)==3:
            kind = 1
        elif odd==3 and nonresonant(marks,p):
            kind = 2
        else:
            continue
        total = sum(bits[y%size] for y in orbit)
        assert total==len(orbit)//2,(p,tape)
        counts[kind]+=1
        parity = tape.count("1")%2
        maximum[parity]+=total
        domain[parity]+=len(orbit)
    print(f'p={p} independent size={sum(bits)} sharp necklaces (one odd gap, odd triangles, additional nonresonant three-block)={counts} induced domains={domain} simple maxima={maximum}',flush=True)


if __name__=='__main__':
    for p in map(int,argv[1:] or ('5','7')):
        verify(p)
