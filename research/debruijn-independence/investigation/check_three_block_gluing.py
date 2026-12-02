"""Check the triangle repair of the tagged three-block construction on physical words."""
from collections import Counter
from sys import argv
from check_all_triangles import circle_bit
from check_one_gap_extension import descents, context
from check_prime_selector_three_runs import gaps
from check_tagged_three_blocks import at, layout
from check_triangle_extension import low_side, mirror, nonresonant


def verify(p):
    m=3*p
    n=m-1
    size=1<<n
    bits=bytearray(size)
    protected=bytearray(size)
    old=bytearray(size)
    for x in range(size):
        w=format(x,f'0{n}b')
        marks=tuple(descents(w))
        changes=sum((b-a)%2 for a,b in zip(marks,marks[1:]))
        old[x]=bits[x]=at(w+'0',marks,p,m-1) if marks else w.count('1')%2==0
        if changes<=1 or len(marks)==3:
            protected[x]=1
        if changes==1:
            first_even=marks[0]%2
            v=w[1:] if first_even else w[:-1]
            if len(context(v)[1])==p+2:
                z=low_side(v,p)
                bits[x]=z if first_even else 1-z
        if changes==2 and len(marks)==3 and not nonresonant(marks,p):
            v=mirror(w)
            bits[x]=circle_bit(v,descents(v),p)
    for x,b in enumerate(bits):
        if b and protected[x] and not old[x]:
            for y in ((2*x)%size,(2*x+1)%size,x//2,(x+size)//2):
                if not protected[y]:
                    bits[y]=0
    for x,b in enumerate(bits):
        if b:
            for y in ((2*x)%size,(2*x+1)%size):
                assert y==x or not bits[y]
    seen=bytearray(2*size)
    audit=Counter()
    for x in range(2*size):
        if seen[x]:
            continue
        orbit=[]
        y=x
        while not seen[y]:
            seen[y]=1
            orbit.append(y)
            y=(2*y)%(2*size)+(y>>n)
        if len(orbit)==1:
            continue
        tape=format(x,f'0{m}b')
        marks=tuple(descents(tape+tape[:1]))
        s=sum(g%2 for g in gaps(m,marks))
        if s>3:
            continue
        total=sum(bits[y%size] for y in orbit)
        if s==1 or len(marks)==3:
            assert total==len(orbit)//2
        audit[s,total==len(orbit)//2]+=1
    print(f'm={m} word changes={sum(a!=b for a,b in zip(old,bits))} one-gap sharp={audit[1,True]} three-gap sharp/missed={audit[3,True]}/{audit[3,False]}',flush=True)
    layout.cache_clear()


if __name__=='__main__':
    for p in map(int,argv[1:] or ('5','7')):
        verify(p)
