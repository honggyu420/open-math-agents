"""Check the 14-necklace obstruction to the smallest maximizing rotation."""
from functools import lru_cache

# a=B, b=A, c=2A+B, d=3A.  Root phase is at the beginning of each word.
PART = {"a": (0,1), "b": (1,0), "c": (2,1), "d": (3,0)}
PATHS = ["""
bbadbbbbbbdabbadb adbbbbbbdabbadbbb bbbbbbdabbadbbbad bbbbdabbadbbbadbb
bbdabbadbbbadbbbb dabbadbbbadbbbbbb bbadbbbadbbbbbbda cbbbadbbbadbbbbbb
bbadbbbadbbbbbadb adbbbadbbbbbadbbb bbbadbbbbbadbbbad bbbadbbbbbadbbbbc
abbadbbbbbadbbbbd bdabbadbbbbbadbbb bbbdabbadbbbbbadb dbbbbdabbadbbbbba
bbbbbdabbadbbbbbc cbbbbbbdabbadbbbb dbbbbbbdabbadbbba badbbbbbbdabbadbb
bbbadbbbbbbdabbad
""".split(), """
bbbadbbbbbbdabbad bbbadbbbbbbdabbbc abbadbbbbbbdabbbd bdabbadbbbbbbdabb
bbbdabbadbbbbbbda dabbbdabbadbbbbbb bbdabbbdabbadbbbb bbbbdabbbdabbadbb
bbbbbbdabbbdabbad bbbbbbdabbbdabbbc abbbbbdabbbdabbbd bdabbbbbdabbbdabb
bbbdabbbbbdabbbda cbbbbdabbbbbdabbb bbbdabbbbbdabbadb bdabbbbbdabbadbbb
abbbbbdabbadbbbbd bbbbdabbadbbbbbcb bbbbdabbadbbbbbbc bbdabbadbbbbbbdab
dabbadbbbbbbdabbb bbadbbbbbbdabbbda cbbbadbbbbbbdabbb bbadbbbbbbdabbadb
""".split()]


def rotate(seq, i):
    return seq[i:]+seq[:i]


def add(u,v):
    return (u[0]+v[0],u[1]+v[1])


def nominal(x):
    return 5*x[0]+3*x[1]


def positive_everywhere(d):
    # d[0] A + d[1] B = d[0] (A-B) + (d[0]+d[1]) B.
    return d != (0,0) and d[0] >= 0 and sum(d) >= 0


@lru_cache(None)
def pivot(w):
    gs = [PART[x] for x in w]
    assert len(gs)==17 and tuple(map(sum,zip(*gs)))==(20,3)
    rooted = [rotate(gs,i) for i in range(17)]
    assert len(set(map(tuple,rooted)))==17
    scores = [tuple(sum((-1)**j*g[t] for j,g in enumerate(word)) for t in (0,1))
              for word in rooted]
    p = min(range(17), key=lambda i: (-nominal(scores[i]),tuple(map(nominal,rooted[i]))))
    for j in range(17):
        if j==p:
            continue
        d = tuple(x-y for x,y in zip(scores[p],scores[j]))
        if d==(0,0):
            # p must be lexicographically SMALLER than the other tied root.
            a,b=next((a,b) for a,b in zip(rooted[p],rooted[j]) if a!=b)
            d=(b[0]-a[0],b[1]-a[1])
        assert positive_everywhere(d), (w,p,j,d)
    return p


def mate(w):
    p=pivot(w)
    assert p!=0
    return rotate(w, 1 if (-p)%17%2 else -1)


def demands(w):
    g=[PART[x] for x in w]
    # Each resulting gap tuple starts at the first endpoint of its unique even gap.
    deleting_root=(add(g[-1],g[0]),*g[1:-1])
    deleting_previous=(add(g[-2],g[-1]),*g[:-2])
    return {deleting_root:1, deleting_previous:0}


def direct_physical_check(necklaces):
    """Independent check at m=109 with actual coordinates; no path or mate clauses."""
    families=[]
    for w in necklaces:
        g=[nominal(PART[c]) for c in w]
        s=[0]
        for d in g[:-1]:
            s.append(s[-1]+d)
        m=sum(g)
        assert m==109
        sums=[sum((-1)**j*g[(i+j)%17] for j in range(17)) for i in range(17)]
        p=min(range(17),key=lambda i:(-sums[i],rotate(g,i)))
        choices=[]
        for t in range(17):
            if (t-p)%17%2:
                continue
            demand={}
            for j in range(17):
                if j==t:
                    continue
                child=s[:j]+s[j+1:]
                gaps=[(b-a)%m for a,b in zip(child,child[1:]+child[:1])]
                even=next(i for i,d in enumerate(gaps) if d%2==0)
                key=tuple(rotate(gaps,even))
                value=(s[t]-s[j])%m%2
                if key in demand and demand[key]!=value:
                    break
                demand[key]=value
            else:
                choices.append(demand)
        families.append(choices)

    # Precompute which physical leader ranks agree across each shared child.
    support={}
    for i,rows in enumerate(families):
        for j,other in enumerate(families):
            if i==j:
                continue
            for a,demand in enumerate(rows):
                support[i,j,a]=sum(1<<b for b,decisions in enumerate(other)
                                   if all(decisions.get(k,v)==v for k,v in demand.items()))

    def search(domains):
        while True:
            changed=False
            for i,choices in enumerate(domains):
                new=choices
                for a in range(len(families[i])):
                    if choices>>a&1 and any(j!=i and not (support[i,j,a]&domain)
                                            for j,domain in enumerate(domains)):
                        new &= ~(1<<a)
                if not new:
                    return False
                if new!=choices:
                    domains[i]=new
                    changed=True
            if not changed:
                break
        undecided=[i for i,mask in enumerate(domains) if mask&(mask-1)]
        if not undecided:
            return True
        i=min(undecided,key=lambda j:bin(domains[j]).count("1"))
        for a in range(len(families[i])):
            if domains[i]>>a&1:
                other=domains[:]
                other[i]=1<<a
                if search(other):
                    return True
        return False

    assert not search([(1<<len(choices))-1 for choices in families])


def check():
    necklaces=set()
    for path in PATHS:
        for w in path:
            pivot(w)
            necklaces.add(min(rotate(w,j) for j in range(17)))
        for x,y in zip(path,path[1:]):
            d1,d2=demands(x),demands(mate(y))
            assert any(k in d2 and d2[k]!=v for k,v in d1.items()),(x,y)
    assert PATHS[0][-1]==PATHS[1][0]==mate(PATHS[0][0])
    assert PATHS[1][-1]==PATHS[0][0] and len(necklaces)==14
    direct_physical_check(sorted(necklaces))
    print("14 pure necklaces, all with 17 marks; implication lengths 20 and 23")
    print("A>B>0 verified symbolically; direct independent obstruction at circumference 109")


if __name__=="__main__":
    check()
