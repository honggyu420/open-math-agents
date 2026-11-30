"""Two local circles force incompatible lower choices at prime circumference 149."""
from functools import lru_cache
from itertools import combinations
from check_prime_selector_five_table import choose_mask

M=149
D=(0,4,57,64,67,98,103,116)
W=(0,59,64,67,98,103,116)
Q=(0,64,67,98,103,116)
REPAIR=(0,4,57,103,116)
RANKS=(5,2,5,2,5,4,2,2,3,4,2,2,0,0,2,4,4,4,4,4,1,5,3,4,4,0,4,4,1,1,1,1,3,0,5,5,5,5,3,0,0,3,4,0)


def deletions(shape):
    return [shape[:i]+shape[i+1:] for i in range(len(shape))]


def domain(shape,children):
    """A necessary test even when children are shared with other shapes."""
    return tuple(a for a in shape if all(j==a or any((a-j)%M%2==(b-j)%M%2 for b in opts)
                                         for j,opts in zip(shape,children)))


def relaxed(edit=None,verbose=False):
    @lru_cache(None)
    def five(s):
        if s!=edit: return (choose_mask(M,s),)
        return domain(s,[(choose_mask(M,f),) for f in deletions(s)])

    @lru_cache(None)
    def six(s):
        return domain(s,[five(f) for f in deletions(s)])

    results=[]
    assert six(Q)==(0,64) if edit is None else True
    for value in six(Q):
        def seven(s):
            return domain(s,[(value,) if f==Q else six(f) for f in deletions(s)])
        w=seven(W)
        rows=[seven(f) for f in deletions(D)]
        d=domain(D,rows)
        if verbose: print(f"shared choice {value}, W candidates {w}, D candidates {d}, D deletion domains {rows}")
        if w and d: results.append(value)
    return results


def replay_repair():
    shapes=sorted({s for u in (D,W) for k in range(4,len(u)+1)
                   for s in combinations(u,k)},key=lambda s:(len(s),s))
    upper=[s for s in shapes if len(s)>=6]
    assert len(upper)==len(RANKS)
    selected={s: s[i] for s,i in zip(upper,RANKS)}
    selected.update({s:103 if s==REPAIR else choose_mask(M,s) for s in shapes if len(s)<=5})
    for s,x in selected.items():
        if len(s)==4: continue
        for j,child in zip(s,deletions(s)):
            if j!=x: assert (x-j)%M%2==(selected[child]-j)%M%2
    print(f"single five-mark repair {REPAIR}: 57 to 103, all {len(upper)} larger choices passed")


if __name__=="__main__":
    assert relaxed(verbose=True)==[]
    fives={s for u in (D,W) for s in combinations(u,5)}
    viable=[s for s in fives if relaxed(s)]
    assert viable==[REPAIR]
    replay_repair()
