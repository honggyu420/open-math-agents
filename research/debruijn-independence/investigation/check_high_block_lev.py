"""Check high-block examples and the binary construction with integer arithmetic."""
from check_lev_parity_repair import check


def multiplier_bits(s):
    # Euler circuit on s-bit states, with the next bit labeling each edge.
    mask=(1<<s)-1
    next_bit=[0]*(1<<s)
    stack=[(0,None)]
    back=[]
    while stack:
        a,b=stack[-1]
        if next_bit[a]<2:
            e=next_bit[a]
            next_bit[a]+=1
            stack.append((((a<<1)|e)&mask,e))
        else:
            stack.pop()
            if b is not None:
                back.append(b)
    cycle=back[::-1]
    word=[1]+cycle+cycle[:s]+[1]
    assert len(word)==2**(s+1)+s+2
    assert len({tuple(word[j:j+s+1]) for j in range(1,1+len(cycle))})==2**(s+1)
    return sum(b<<i for i,b in enumerate(word))


def large_geometry(s):
    d=multiplier_bits(s)
    B=d.bit_length()
    # The geometric inequalities require no primality. This choice lets us
    # check prescribed coordinate cells even for d with hundreds of bits.
    t=(1<<(3*B+5))+1
    two=2
    m=two*t-1
    c=2*two*d
    C=two*d
    L=(m-1).bit_length()
    full=sorted({0}|{c*((m+(1<<j)-1)//(1<<j))%m for j in range(1,L+1)})
    assert len(full)==L+1 and all((x+1)%m not in full for x in full)
    assert all(x%2==0 for x in full if x<=C)
    cells=[set() for _ in range(1<<s)]
    for x in full:
        cells[x*(1<<s)//m].add(x%2)
    assert all(len(cell)==2 for cell in cells)
    odd_gaps=sum(((y-x)%m)%2 for x,y in zip(full,full[1:]+full[:1]))
    assert odd_gaps>=1<<s
    print('cell depth',s,'multiplier bits',B,'top marks',len(full),'odd gaps',odd_gaps)


if __name__=='__main__':
    for example in ((137,11,7),(373,23,9),(1429,103,11),(4721,235,13)):
        check(*example)
    for s in range(1,7):
        large_geometry(s)

