"""Independent dynamic counts of linear words and admitted primitive necklaces."""
from collections import defaultdict
from fractions import Fraction
from math import comb,gcd


def transition(state, next_bit, position):
    previous,first,last,switches=state
    if previous and not next_bit:
        parity=position%2
        switches+=int(last>=0 and parity!=last)
        if switches>7:
            return None
        first=parity if first<0 else first
        last=parity
    return next_bit,first,last,switches


def count(length,circular):
    result=0
    for start in (0,1):
        states={(start,-1,-1,0):1}
        for pos in range(length-1):
            following=defaultdict(int)
            for state,amount in states.items():
                for b in (0,1):
                    value=transition(state,b,pos)
                    if value is not None:
                        following[value]+=amount
            states=following
        if not circular:
            result+=sum(states.values())
            continue
        for state,amount in states.items():
            closed=transition(state,start,length-1)
            if closed is None:
                continue
            _,first,last,switches=closed
            if first>=0 and switches+int(first==last)<=7:
                result+=amount
    return result


def coefficients(m):
    full=Fraction(0)
    for odd in (1,3,5,7):
        j=(m-3*odd)//2
        if j>=0:
            full+=Fraction(2**odd*comb(odd+j-1,j)*3**j,odd)
    j=(m-27)//2
    pointed=512*sum((j-b+1)*comb(7+b,7)*3**b for b in range(j+1))
    return full,pointed


def check(n):
    m=n+1
    assert m%2 and gcd(m,105)==1
    full,pointed=coefficients(m)
    words=count(n,False)
    assert m*full==count(m,True)
    assert words==1+m*full/2+pointed
    alpha=1+Fraction(words-1-full/2,2)
    assert alpha==1+Fraction(n//2*full+pointed,2) and alpha.denominator==1
    return words,int(alpha)


if __name__=='__main__':
    for n in range(2,151,2):
        if gcd(n+1,105)==1:
            result=check(n)
            if n in (40,66,100,148):
                print(n,*result)
