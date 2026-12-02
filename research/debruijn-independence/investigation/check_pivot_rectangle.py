"""Check a two-parameter enlargement of the fixed-pivot certificate chamber."""
from check_smallest_pivot_chamber import PATHS, rotate

LABELS = dict(zip('abcd', [(0, 0), (1, 0), (0, 1), (1, 1)]))


def roots(word):
    return [rotate(word, i) for i in range(len(word))]


def alternating(word):
    return tuple(sum((-1)**i * g[j] for i, g in enumerate(word)) for j in range(2))


def pivot(word):
    words = roots(tuple(LABELS[x] for x in word))
    scores = [alternating(w) for w in words]
    # A nominal interior point breaks ties identically to the original proof.
    nominal = lambda g: g[0]+5*g[1]
    p = min(range(17), key=lambda i: (-nominal(scores[i]), tuple(map(nominal, words[i]))))
    for i in range(17):
        if i==p:
            continue
        a,b = scores[p],scores[i]
        if a==b:
            # Positive lex gap means the favored rotation starts smaller.
            b,a = next((q,r) for q,r in zip(words[p],words[i]) if q!=r)
        diff = tuple(q-r for q,r in zip(a,b))
        assert min(diff)>=0 and max(diff)>0, (word,p,i,diff)
    return p


def mate(w):
    p=pivot(w)
    assert p
    return rotate(w,1 if (-p)%17%2 else -1)


def demands(w):
    gaps=tuple(LABELS[c] for c in w)
    def merge(a,b):
        return tuple(x+y for x,y in zip(a,b))
    return {(merge(gaps[-1],gaps[0]),*gaps[1:-1]):1,
            (merge(gaps[-2],gaps[-1]),*gaps[:-2]):0}


def main():
    words=set(w for path in PATHS for w in path)
    for w in words:
        assert 'b' in w and 'd' in w
        assert tuple(map(sum,zip(*(LABELS[x] for x in w)))) == (14,3)
    for path in PATHS:
        for x,y in zip(path,path[1:]):
            a,b=demands(x),demands(mate(y))
            assert any(k in b and b[k]!=v for k,v in a.items())
    assert PATHS[0][0]==PATHS[1][-1]
    assert PATHS[0][-1]==PATHS[1][0]==mate(PATHS[0][0])
    necklaces={min(roots(w)) for w in words}
    assert len(necklaces)==14
    at_85={min(roots(tuple(sum(LABELS[x]) for x in w))) for w in words}
    assert len(at_85)==12
    attainable=lambda n:any((n-85-28*i)%6==0 and n>=85+28*i for i in (0,1,2))
    assert not attainable(135) and all(attainable(m) for m in (137,139,141))
    print('Rectangular symbolic chamber verified. At most 14 necklaces; 12 at m=85.')
    print('Physical circumferences 85+28i+6j include 97, 103, and every odd m>=137.')


if __name__=='__main__':
    main()
