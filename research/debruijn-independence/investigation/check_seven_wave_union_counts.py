"""Count sharp full and boundary necklaces in the odd-gap/long-gap union."""
from fractions import Fraction
from math import gcd
from check_seven_wave_counts import check as seven_only


def convolution(a,b,m):
    return [sum(a[j]*b[t-j] for j in range(t+1)) for t in range(m+1)]


def sequence(g,m):
    a=[1]+[0]*m
    for t in range(1,m+1):
        a[t]=sum(g[j]*a[t-j] for j in range(2,t+1))
    return a


def counts(n):
    m=n+1; L=m//3
    assert n%2==0 and gcd(m,105)==1
    G=[max(0,d-1) for d in range(m+1)]
    C=[v if d<=L else 0 for d,v in enumerate(G)]
    allseq,shortseq=sequence(G,m),sequence(C,m)
    full=Fraction(sum(d*(G[d]*allseq[m-d]-C[d]*shortseq[m-d]) for d in range(2,m+1)),m)
    O=[v if d%2 else 0 for d,v in enumerate(C)]
    E=[v if not d%2 else 0 for d,v in enumerate(C)]
    K=convolution(O,sequence(E,m),m)
    power=[1]+[0]*m
    for s in range(1,8):
        power=convolution(power,K,m)
        if s%2:
            full+=Fraction(power[m],s)
    tail=[[0]*11 for _ in range(m+1)];tail[0][0]=1
    for t in range(2,m+1):
        for d in range(2,min(t,L)+1):
            for q,x in enumerate(tail[t-d]):
                tail[t][min(10,q+d%2)]+=(d-1)*x
    boundary=0
    for a in range(2,L+1):
        for b in range(2,L+1):
            q=a%2+b%2
            if a+b>L:
                factor=sum(tail[m-a-b][9-q:])
            elif q==2:
                factor=tail[m-a-b][7]
            else:
                factor=0
            boundary+=(a-1)*(b-1)*factor
    vertices=1+m*full/2+boundary
    alpha=1+(n//2*full+boundary)/2
    assert vertices.denominator==alpha.denominator==1
    return int(vertices),int(alpha)


def brute(n):
    m=n+1;v=0
    for x in range(1<<n):
        d=[i for i in range(n-1) if (x>>i)&3==1]
        g=[(b-a)%m or m for a,b in zip(d,d[1:]+d[:1])]
        v+=not g or sum(z%2 for z in g)<=7 or 3*max(g)>m
    return v


def direct_vertices(n):
    m=n+1; result=n+1
    for first in range(n-1):
        dp=[[0]*18 for _ in range(n-1)]
        dp[first][0]=first+1
        for last in range(first,n-1):
            for state,amount in enumerate(dp[last]):
                if not amount:
                    continue
                long_gap,changes=divmod(state,9)
                if changes<=7 or long_gap or 3*(m+first-last)>m:
                    result+=amount*(n-last-1)
                for new in range(last+2,n-1):
                    d=new-last
                    new_state=9*int(long_gap or 3*d>m)+min(8,changes+d%2)
                    dp[new][new_state]+=(d-1)*amount
    return result


if __name__=='__main__':
    for n in range(2,21,2):
        if gcd(n+1,105)==1:
            assert counts(n)[0]==brute(n)
    for n in (36,40,66,100,148):
        v,a=counts(n);v0,a0=seven_only(n)
        if n<=66:
            assert v==direct_vertices(n)
        print(n,'vertices',v,'simple',a,'additional',v-v0,a-a0)
