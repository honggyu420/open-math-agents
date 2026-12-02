"""Check both full optima with the forbidden three-block phases removed."""
from math import gcd
from pathlib import Path
import gzip

ROOT=Path(__file__).resolve().parent


def check(m, strong, source=None):
    p=m//3
    n=m-1
    data=gzip.decompress((ROOT/(source or f'forest-three-block-global-{m}.bits.gz')).read_bytes())
    assert len(data)==2**(n-3)
    selected={w for w in range(2**n) if data[w//8]>>(w%8)&1}
    necklaces=sum(2**gcd(m,i) for i in range(m))//m
    bound=2**(n-1)-necklaces//4+1
    def verify(s,simple):
        assert len(s)==bound-int(not simple)
        for w in s:
            for v in ((2*w)%2**n,(2*w+1)%2**n):
                if v in s and not (simple and w==v):
                    return False
        for a in range(2**p):
            for c in range(a%2,2**p,2):
                if a!=c:
                    w=(a<<(2*p-1))|(c<<(p-1))|(a>>1)
                    assert (w in s)!=((2*w+a%2)%2**n in s)
        if strong:
            for z in range(2**(2*p)):
                if z>>p==z%2**p:
                    continue
                zz=(2*z)%2**(2*p)|(z>>(2*p-1))
                w=(z<<(p-1))|(z>>(p+1))
                v=(zz<<(p-1))|(zz>>(p+1))
                assert (w in s)!=(v in s)
                mass=sum(((-1)**j)*((z>>(2*p-1-j))&1) for j in range(2*p))
                assert not mass or (w in s)==(mass>0)
        return True
    assert verify(selected,True)
    for side in ('low','high'):
        rail={((1<<t)-1)<<(n-t if side=='high' else 0) for t in range(n+1)}
        if verify(selected^rail,False):
            break
    else:
        raise ValueError('neither monotone rail gives a loop-retained optimum')
    print(f'm={m}: full optima {bound}, {bound-1}, all {2**(2*p-1)-2**p} forbidden pairs avoided, '
          f'{side} rail; complete frame condition={strong}.')


if __name__=='__main__':
    for size in (9,15,21):
        check(size,size<21)
    check(21,True,'forest-full-frame-21.bits.gz')
