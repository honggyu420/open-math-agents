"""Enumerate the single-pivot repairs and the successor obstruction on 14 necklaces."""
from check_smallest_pivot_chamber import PART, PATHS, nominal, pivot, rotate


def shape_data():
    words=sorted({min(rotate(w,j) for j in range(17)) for path in PATHS for w in path})
    all_rows=[]
    max_sites=[]
    for w in words:
        gs=tuple(PART[x] for x in w)
        scores=[sum((-1)**j*nominal(g) for j,g in enumerate(rotate(gs,i))) for i in range(17)]
        max_sites.append([i for i,score in enumerate(scores) if score==max(scores)])
        rows=[]
        for t in range(17):
            required={}
            for j in range(17):
                if j==t:
                    continue
                # Uniquely even gap first; it is determined by the total 20A+3B
                # and the 15 remaining ordinary gaps, which have distinct labels.
                key=rotate(w,j+1)[:15]
                b=(t-j)%17%2
                if key in required and required[key]!=b:
                    rows.append(None)
                    break
                required[key]=b
            else:
                rows.append(required)
        all_rows.append(rows)
    return words,all_rows,max_sites


def solve(words,rows,active_pivots):
    allowed=[]
    for i,w in enumerate(words):
        allowed.append(sum(1<<t for t,d in enumerate(rows[i]) if d is not None
            and any((t-q)%17%2==0 for q in active_pivots[i])))

    # Two ranks are compatible when they give no contrary endpoint on a common child.
    support={}
    for i,opts in enumerate(rows):
        for j,other in enumerate(rows):
            if i==j:
                continue
            for a,d in enumerate(opts):
                if d is None:
                    continue
                support[i,j,a]=sum(1<<b for b,e in enumerate(other) if allowed[j]>>b&1
                                   and all(e.get(k,v)==v for k,v in d.items()))

    def search(domains):
        while True:
            changed=False
            for i,choices in enumerate(domains):
                new=choices
                for a in range(17):
                    if choices>>a&1 and any(j!=i and not support[i,j,a]&dom
                                            for j,dom in enumerate(domains)):
                        new &= ~(1<<a)
                if not new:
                    return None
                if new!=choices:
                    domains[i]=new
                    changed=True
            if not changed:
                break
        unfixed=[i for i,v in enumerate(domains) if v&(v-1)]
        if not unfixed:
            return [v.bit_length()-1 for v in domains]
        i=min(unfixed,key=lambda j:bin(domains[j]).count("1"))
        for t in range(17):
            if domains[i]>>t&1:
                trial=domains[:]
                trial[i]=1<<t
                result=search(trial)
                if result is not None:
                    return result
        return None
    return search(allowed)


def check():
    words,rows,max_sites=shape_data()
    pins=[[pivot(w)] for w in words]
    assert solve(words,rows,pins) is None
    assert solve(words,rows,[[(p[0]+1)%17] for p in pins]) is None
    print("Pinning every successor is also impossible on the same fourteen necklaces.")
    singles=[]
    for i,w in enumerate(words):
        choices=pins[:]
        choices[i]=list(range(17))
        assert solve(words,rows,choices) is not None
        repairs=[]
        for q in max_sites[i]:
            if q==pins[i][0]:
                continue
            choices[i]=[q]
            if solve(words,rows,choices) is not None:
                repairs.append(q)
        if repairs:
            singles.append(i)
            print(w, "original", pins[i][0], "valid maximizing replacements", *repairs)
    assert singles==[0,1,3,6,8,11]
    print("All fourteen are individually repairable with an unrestricted change.")


if __name__=="__main__":
    check()
