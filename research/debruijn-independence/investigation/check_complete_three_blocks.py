"""Binary word and necklace replays for the all-order three-block theorem."""
from math import comb
from random import Random
from sys import argv

from check_one_gap_extension import descents
from check_prime_selector_three_runs import gaps
from check_tagged_three_blocks import layout


def best(tape, tops, p, i, guard=True):
    """Compare only candidates whose entire (p-1)-letter packet is visible."""
    m = 3*p
    if len(tops) == 1:
        return tops[0]
    visible = [x for x in tops if (i-x)%m >= p-1]
    if len(visible) == 1:
        return visible[0]
    ranks = []
    for x in visible:
        word = (tape+tape)[x:x+p-1]
        valid = all(word[k:k+2]!='10' for k in range(2,p-2,2))
        ranks.append((valid if guard else True,word))
    tied = [x for x,r in zip(visible,ranks) if r==max(ranks)]
    def tag(x):
        return int(tape[(x+p-1)%m])
    if len(tied)==1:
        return tied[0]
    if len(tied)==2:
        x,y=tied
        if (y-x)%m!=p:
            x,y=y,x
        return y if tag(x) else x
    return next((x for k,x in enumerate(tied) if not tag(x) and tag(tied[k-1])),None)


def feature(tape, marks, p, i, guard=True):
    m=3*p
    if not marks:
        return (tape.count('1')-int(tape[i]))%2==0
    desc=layout(marks,m)
    if desc[0]==1:
        _,end,strict,weak=desc
        a=strict
        if strict!=weak and best(tape,(end,weak),p,i,guard)==weak:
            a=weak
    elif desc[0]==3:
        top=desc[1]
        a=best(tape,top,p,i,guard)
        if a is None:
            # The three disjoint packets leave just their final sites uncovered.
            assert (i-top[0])%p==p-1
            return 0
    else:
        return 0
    return 1-((a-i)%m)%2


def member(w):
    p=(len(w)+1)//3
    marks=tuple(descents(w))
    v=feature(w+'0',marks,p,len(w))
    assert v==feature(w+'1',marks,p,len(w))
    return v


def bounds(m):
    h=(m-1)//2
    def coeff(k,degree):
        if degree<3*k or (degree-3*k)%2:
            return 0
        j=(degree-3*k)//2
        return 2**k*comb(j+k-1,k-1)*3**j
    a=2*3**((m//3-3)//2) if m%3==0 and m>=9 else 0
    one,three=coeff(1,m),coeff(3,m)
    boundary=sum((g-1)*coeff(4,m-g) for g in range(3,m,2))
    num=h*(3*one+three)+3*boundary-a
    assert num%6==0
    alpha=1+num//6
    full=one+(three+2*a)//3
    return 2*alpha-1+full//2,alpha


def verify_tape(tape,trace):
    m=len(tape)
    marks=tuple(descents(tape+tape[:1]))
    if not marks:
        return
    gs=gaps(m,marks)
    s=sum(g%2 for g in gs)
    assert not any(x and y for x,y in zip(trace,trace[1:]+trace[:1])),(tape,trace)
    if s<=3:
        period=next(d for d in range(1,m+1) if m%d==0 and tape[:d]*(m//d)==tape)
        assert sum(trace)==(m-m//period)//2,(tape,trace)
    elif s==5:
        for j,t in enumerate(marks):
            if gs[j]%2 and gs[j-1]%2:
                assert trace[t]+trace[(t+1)%m]==1,(tape,t,trace)


def exhaustive(p):
    m=3*p
    n=m-1
    size=1<<n
    membership=bytearray(size)
    covered=0
    for w in range(size):
        s=format(w,f'0{n}b')
        marks=descents(s)
        changes=sum((b-a)%2 for a,b in zip(marks,marks[1:]))
        covered+=changes<=3
        membership[w]=member(s)
    looped=bytearray(membership)
    for ones in range(n+1):
        word=(1<<ones)-1
        looped[word]=1-membership[word]
    for simple,chosen in ((True,membership),(False,looped)):
        for w,b in enumerate(chosen):
            if b:
                for y in ((w*2)%size,(w*2+1)%size):
                    assert (simple and w==y) or not chosen[y]
    seen=bytearray(2*size)
    for x in range(2*size):
        if seen[x]:
            continue
        tape=format(x,f'0{m}b')
        orbit=[]
        y=x
        while not seen[y]:
            seen[y]=1
            orbit.append(y%size)
            y=(2*y)%(2*size)+(y>>n)
        for chosen in (membership,looped):
            trace=[chosen[w] for w in orbit]
            verify_tape(tape,trace*(m//len(trace)))
    assert (covered,sum(membership))==bounds(m)
    assert sum(looped)==sum(membership)-1
    print('word length',n,'vertices',covered,'simple maximum',sum(membership),'with loops',sum(looped),flush=True)
    layout.cache_clear()


def decorated_tape(m,marks,zeros):
    tape=['1']*m
    for t,k in zip(marks,zeros):
        for j in range(1,k+1):
            tape[(t+j)%m]='0'
    return ''.join(tape)


def stress(p,rng,trials=500):
    m=3*p
    checked=0
    for trial in range(trials):
        if trial%4==0:
            lengths=[p,p,p]
        elif trial%4==1:
            d=rng.randrange(1,(p-1)//2)*2
            lengths=[p,p-d,p+d]
            if rng.randrange(2):
                lengths.reverse()
        else:
            k=rng.choice((1,3,5))
            lengths=[3]*k
            for _ in range((m-3*k)//2):
                lengths[rng.randrange(k)]+=2
        t=0
        marks=[]
        for g in lengths:
            marks.extend([t]+[t+j for j in range(3,g-1,2) if rng.randrange(3)==0])
            t+=g
        gs=gaps(m,marks)
        tapes=[decorated_tape(m,marks,[rng.randrange(1,g) for g in gs])]
        if len(lengths)==3:
            insertions=[j for k,t in enumerate(marks) for j in ((t+u)%m for u in range(3,gs[k]-2,2)) if gs[k]%2==0]
            if insertions:
                new=sorted(marks+[rng.choice(insertions)])
                tapes.append(decorated_tape(m,new,[rng.randrange(1,g) for g in gaps(m,new)]))
        for tape in tapes:
            trace=[member((tape+tape)[i+1:i+m]) for i in range(m)]
            verify_tape(tape,trace)
            checked+=1
    print('circumference',m,'targeted physical tapes checked',checked,flush=True)
    layout.cache_clear()


def boundary_witness():
    p=11
    marks=[0,3,6,9,22]
    tape=decorated_tape(33,marks,[1,1,1,1,10])
    child=tuple(t for t in marks if t!=9)
    assert [feature(tape,child,p,i,False) for i in (9,10)]==[0,0]
    assert sum(feature(tape,child,p,i) for i in (9,10))==1
    print('verified boundary guard witness at circumference 33',flush=True)


if __name__=='__main__':
    for p in map(int,argv[1:] or ('3','5','7')):
        exhaustive(p)
    boundary_witness()
    rng=Random(321)
    for p in (9,11,13,17,23):
        stress(p,rng)
