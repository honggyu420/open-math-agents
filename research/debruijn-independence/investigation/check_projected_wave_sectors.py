"""Check the all-size gap-dichotomy statement and an off-sector failure."""
from collections import Counter
from functools import cache
from itertools import accumulate
from check_multiscale_waves import rim
from check_skeleton_lift import records


def state_function(m):
    @cache
    def state(w):
        if len(w)==1:
            reached=3*w[0]>m
            return reached,int(not reached)
        center,bit=state(w[1:-1])
        if center:
            return True,1-bit
        if state(w[:-2])[0] or state(w[2:])[0]:
            return True,0
        if 3*sum(w)<m:
            return False,1
        k=len(w)+2
        xs=(0,*accumulate(w))
        i=min(range(k-1),key=lambda j:k*xs[j]-m*j)
        return not i%2,i%2
    return state


def check(m):
    state=state_function(m)
    counts=Counter()
    for g in records(m):
        if not g[0]%2:
            break
        k=len(g)
        if k<5:
            continue
        if all((k-2)*d<m or 3*d>m for d in g):
            b=rim(m,g,lambda w:state(w)[1])
            assert sum(x==y for x,y in zip(b,b[1:]+b[:1]))==1, (m,g,b)
            counts[k]+=1
    if m==29:
        g=(3,3,3,3,3,5,9)
        assert rim(m,g,lambda w:state(w)[1])==[0,0,1,0,0,0,1]
    return counts


if __name__=='__main__':
    total=Counter()
    for m in (17,19,23,29,31,37,41,43,47):
        total.update(check(m))
    print('Admitted necklaces tested by mark count',sorted(total.items()))
