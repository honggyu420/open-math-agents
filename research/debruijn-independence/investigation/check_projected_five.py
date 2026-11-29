"""Check the five marked windows for all even n>=10, with only z3-solver."""
from z3 import And, If, Int, Or, Solver, Sum, unsat


def bit(condition):
    return If(condition, 1, 0)


def clip(a, x):
    return If(x < 1, 1, If(x >= a, a-1, x))


def split(a,b,c):
    half = (b+c)//2 if isinstance(b+c,int) else (b+c)/2
    even = If(b%2==0, If(And(b<c,c<a),a-1,a-2),
              If(b==1,If(a<=c,2,1),If(b>a,a-half,2)))
    odd = If(c==1,a-2,If(a==b,a-c-1,If(a<b,a-c+1,b+1)))
    return clip(a,If(a%2==0,even,odd))


def required3(a,b,c):
    ordinary = b + bit(And(b%2==1,b>=3,a<=c)) + bit(And(c%2==1,c>=3,b<=a-2))
    old = And(a==c,a%2==1,b>=3,b<a)
    new = And(a==b+2,a%2==0,c%2==1,c>=3,c<a-1)
    return And(a>=2,(ordinary+bit(old)+bit(new))%2==1)


def color2(n,i,j):
    d=j-i
    crossed=And(d%2==1,d>=3,i+j<n)
    shifted=And(d%2==1,d>=3,n+1>3*d,(n+1-d)%4==2,i+j==n-1)
    return (1+i+bit(crossed)+bit(shifted))%2


def color3(n,i,j,k):
    a,b,c=n+1-k+i,j-i,k-j
    s=a-1-i
    return (color2(n,a-1,a+b-1)+s+bit(And(required3(a,b,c),split(a,b,c)<=s)))%2


def membership(n):
    a = color3(n,1,4,7)
    b = color3(n,3,6,n-1)
    c = color3(n,3,n-4,n-3)
    d = color3(n,n-7,n-6,n-5)
    e = color3(n,1,2,5)
    # The first-slot fourth placement gives c4(i,j,k,l) = i+c3(j-i,k-i,l-i) mod 2.
    # Each entry is the upward-cut condition at the indicated weight-four edge.
    return [a==1, And(a==0,b==1), And(b==0,c==1), d==1, e==1]


if __name__ == '__main__':
    n=Int('n')
    marked=membership(n)
    s=Solver()
    s.add(n>=10,n%2==0,Or(marked[0],marked[1]!=(n>=14),*marked[2:]))
    assert s.check()==unsat
    # An odd-length arc with equal endpoint labels must spend the unique
    # unselected-unselected edge. Here every one of the five arcs is odd.
    t=Solver()
    t.add(n>=10,n%2==0,Sum([bit(marked[j]==marked[(j+1)%5]) for j in range(5)])<=1)
    assert t.check()==unsat
    print('All five marked memberships verified for every even n >= 10.')
    print('At least three disjoint arcs require an equal edge.')
