"""Check cyclic track constraints, their inverse, and the small exact constructions."""
from itertools import product


def tracks_to_word(t, length):
    w = 0
    for j in reversed(range(length)):
        for a in t:
            w = 2*w+((a>>j)&1)
    return w


def simple_color(w, length):
    bits = format(w, f'0{length}b')
    run = next(i for i,b in enumerate(bits) if b != bits[0])
    return 1 if run%2==0 else 2*int(bits[0])


def check(length, k):
    q = 1 << length
    tracks = range(1,q-1)
    base = {a: set() for a in tracks}
    for a in tracks:
        for b in (0,1):
            z = (2*a+b)%q
            if z in base:
                base[a].add(z)
                base[z].add(a)
    assert all(simple_color(a,length)!=simple_color(b,length) for a in tracks for b in base[a])
    classes = [set() for _ in range(2 if length==2 else 3)]
    for t in product(tracks,repeat=k):
        w = tracks_to_word(t,length)
        for bit in (0,1):
            nxt = t[1:]+((2*t[0]+bit)%q,)
            assert tracks_to_word(nxt,length)==(2*w+bit)%(q**k)
        c = (sum(a-1 for a in t)%2 if length==2 else sum(simple_color(a,length) for a in t)%3)
        classes[c].add(w)
    largest = max(classes,key=len)
    assert all((2*w+b)%(q**k) not in largest for w in largest for b in (0,1))
    assert len(largest) == ((q-2)**k)//(2 if length==2 else 3)
    print(f'track length {length}, tracks {k}, exact symmetric maximum {len(largest)}')


if __name__=='__main__':
    for k in range(2,6):
        for length in (2,3):
            check(length,k)
