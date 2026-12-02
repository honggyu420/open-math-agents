"""Exhaust finite rank fibres of the general whole-block extension criterion."""
from itertools import combinations
import random


def subsets(n):
    return [s for k in range(n+1) for s in combinations(range(n), k)]


class Cuts:
    def __init__(self, n):
        self.masks = subsets(n)
        self.index = {a:i for i,a in enumerate(self.masks)}
        self.nodes = [(a[:i],a[i:]) for a in self.masks for i in range(len(a)+1)]
        self.ids = {c:i for i,c in enumerate(self.nodes)}
        self.above = []
        for left, right in self.nodes:
            reachable = {i for i,(l,r) in enumerate(self.nodes) if left[:len(l)]==l
                         and (not right or (len(r)>=len(right) and r[-len(right):]==right))}
            self.above.append(sum(1<<i for i in reachable))
        # Verify comparability independently by explicit one-mark deletion/insertion.
        for i,(left,right) in enumerate(self.nodes):
            seen,stack={i},[i]
            while stack:
                v = stack.pop()
                x,y = self.nodes[v]
                children = ([(x[:-1],y)] if x else [])
                children += [(x,(j,)+y) for j in range((x[-1]+1) if x else 0, y[0] if y else n)]
                for c in children:
                    h = self.ids[c]
                    if h not in seen:
                        seen.add(h)
                        stack.append(h)
            assert sum(1<<k for k in seen)==self.above[i]
        self.slices = [[self.ids[a[:j],a[j:]] for j in range(len(a)+1)] for a in self.masks]

    def build(self, wins, side, pins):
        forced_ones = forced_zeros = 0
        for a,ids,w in zip(self.masks,self.slices,wins):
            if not w:
                bits = [side]*len(ids)
            elif a in pins:
                bits = [int(j<=a.index(pins[a])) for j in range(len(ids))]
            else:
                bits = [1]+[None]*(len(ids)-2)+[0]
            for i,b in zip(ids,bits):
                if b==1:
                    forced_ones |= self.above[i]
                elif b==0:
                    forced_zeros |= 1<<i
        if forced_ones & forced_zeros:
            return None
        answer = {}
        for a,indices,w in zip(self.masks,self.slices,wins):
            z=[(forced_ones>>j)&1 for j in indices]
            assert z==sorted(z,reverse=True)
            answer[a]=a[sum(z)-1] if w else None
        return answer

    def check(self, election, side):
        for a, choice in election.items():
            for j in a:
                if j!=choice:
                    b=tuple(x for x in a if x!=j)
                    w=election[b]
                    assert (side if choice is None else choice>j)==(side if w is None else w>j)

    def allowed(self, wins, side):
        for a in self.masks[1:]:
            child = a[:-1] if side else a[1:]
            if not wins[self.index[a]] and wins[self.index[child]]:
                return False
        return True


def exercise():
    rng=random.Random(74191)
    for n in (3,4):
        poset=Cuts(n)
        total=compatible=pinned=0
        for code in range(1<<(2**n-1)):
            wins=[False]+[bool(code&(1<<i)) for i in range(2**n-1)]
            for side in (0,1):
                total+=1
                answer=poset.build(wins,side,{})
                assert (answer is not None)==poset.allowed(wins,side)
                if answer is None:
                    continue
                compatible+=1
                poset.check(answer,side)
                if rng.randrange(7):
                    continue
                # Pick a hereditary family and random ranks consistent on it.
                tops=rng.sample(poset.masks,rng.randint(1,3))
                old=[a for a in poset.masks if any(set(a)<=set(t) for t in tops)]
                old_ranks={():None}
                for a in old[1:]:
                    opts=a if wins[poset.index[a]] else (None,)
                    possible=[v for v in opts if all(j==v or (
                        (side if v is None else v>j)==(side if w is None else w>j))
                        for j in a for w in [old_ranks[tuple(x for x in a if x!=j)]])]
                    if not possible:
                        break
                    old_ranks[a]=rng.choice(possible)
                else:
                    pins={a:v for a,v in old_ranks.items() if v is not None}
                    extended=poset.build(wins,side,pins)
                    assert extended is not None and all(extended[a]==v for a,v in pins.items())
                    poset.check(extended,side)
                    pinned+=1
        print(n,'sites,',total,'block-status/side assignments,',compatible,'extendible,',pinned,'partial elections preserved',flush=True)


if __name__=='__main__':
    exercise()
