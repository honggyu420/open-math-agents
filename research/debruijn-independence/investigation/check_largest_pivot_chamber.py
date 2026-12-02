"""Check a symbolic implication obstruction to the largest-rotation alternating pivot."""
from fractions import Fraction

# a=A, b=B, c=A+2B, d=2A+B; positions in a row begin at its asserted phase.
PART = {"a":(1,0), "b":(0,1), "c":(1,2), "d":(2,1)}
PATHS = ["""
abddbaaaabd ddbaaaabdab adbaaaabdac adbaaaabddb baaaabddbad aaabddbadba
abddbadbaaa ddbadbaaaab adbadbaaaac adbadbaaadb badbaaadbad dbaaadbaaca
bddbaaadbaa aabddbaaadb caaabddbaaa aaaabddbaac dbaaaabddba badbaaaabdd
dbaaaabdaca bddbaaaabda dabddbaaaab
""".split(), """
dabddbaaaab abdabddbaaa aaabdabddba abdabddda adabdabdd baadabdabda
dabaadabdab aabaadabdac aabaadabddb baadabddbaa adabddbaaba adabddbaaab
abddbaaaabd
""".split()]


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def turn(w, i):
    return w[i:]+w[:i]


def alternate(gaps):
    return tuple(sum((-1)**j*g[i] for j, g in enumerate(gaps)) for i in (0,1))


def weighted(x):
    return 7*x[0]+6*x[1]


def pivot_and_bounds(w):
    gs = [PART[x] for x in w]
    scores = [alternate(turn(gs, i)) for i in range(len(w))]
    pivot = max(range(len(w)), key=lambda i: (weighted(scores[i]),
                 tuple(map(weighted, turn(gs, i)))))
    constraints = []
    for j in range(len(w)):
        diff = tuple(a-b for a, b in zip(scores[pivot], scores[j]))
        if diff == (0,0):
            for a, b in zip(turn(gs, pivot), turn(gs, j)):
                if a != b:
                    diff = (a[0]-b[0], a[1]-b[1])
                    break
        if diff != (0,0):
            assert weighted(diff) > 0
            constraints.append(diff)
    return pivot, constraints


def mate(w):
    pivot, _ = pivot_and_bounds(w)
    assert pivot != 0
    # Pairs are consecutive, starting one step after the pinned zero.
    partner = 1 if (-pivot)%len(w)%2 else -1
    return turn(w, partner)


def endpoint_key(gs):
    evens = [i for i,g in enumerate(gs) if sum(g)%2 == 0]
    assert len(evens)==1
    return tuple(turn(gs, evens[0]))


def demands(w):
    gs = [PART[x] for x in w]
    # Upper active phase at its root. Delete that root (bit one), or the
    # previous root (bit zero). The two adjacent gaps are merged.
    result = {(endpoint_key([add(gs[-1],gs[0])]+gs[1:-1]),1),
              (endpoint_key([add(gs[-2],gs[-1])]+gs[:-2]),0)}
    # Lower active phase: put an extra mark before the root inside the
    # preceding ordinary gap. Both possible even-side locations are used.
    g = gs[-1]
    for a in range(g[0]+1):
        for b in range(g[1]+1):
            if a+b in (0,sum(g)):
                continue
            before = (a,b)
            after = (g[0]-a,g[1]-b)
            key = endpoint_key(gs[:-1]+[before,after])
            result.add((key,int((a+b)%2==0)))
    return result


def verify():
    assert PATHS[0][-1] == PATHS[1][0] and PATHS[1][-1] == PATHS[0][0]
    assert mate(PATHS[0][0]) == PATHS[0][-1]
    lo, hi = Fraction(0), None
    for path in PATHS:
        for w in path:
            assert tuple(map(sum,zip(*(PART[c] for c in w)))) == (11,6)
            _, inequalities = pivot_and_bounds(w)
            for a,b in inequalities:
                if a>0:
                    lo = max(lo, Fraction(-b,a))
                elif a<0:
                    upper = Fraction(b,-a)
                    hi = upper if hi is None else min(hi,upper)
                else:
                    assert b>0
        for old, new in zip(path,path[1:]):
            first = demands(old)
            second = demands(mate(new))
            assert any((key,1-val) in second for key,val in first), (old,new)
    print("verified implication lengths", *(len(path)-1 for path in PATHS))
    print("open chamber for A/B:", lo, hi)


if __name__ == "__main__":
    verify()
