"""Independently verify the unrestricted order-26 three-block repair and its rail."""
from gzip import decompress
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check():
    p, n, m = 9, 26, 27
    N = 2**n
    mask = N-1
    original = decompress((ROOT.parent/'certificates'/'binary-26.bits.gz').read_bytes())
    patch = decompress((ROOT/'forest-three-block-global-27.xor.gz').read_bytes())
    assert N//8 == len(original) == len(patch)
    pop = [bin(i).count('1') for i in range(256)]
    assert sum(pop[b] for b in patch) == 157512
    data = bytearray(a^b for a,b in zip(original,patch))
    necklaces = sum(2**gcd(m,i) for i in range(m))//m
    bound = N//2 - necklaces//4 + 1
    for simple in (True,False):
        if not simple:
            for t in range(n+1):
                w=((1<<t)-1)<<(n-t)
                data[w//8] ^= 1<<(w%8)
        assert sum(pop[b] for b in data) == bound-int(not simple)
        for byte,bits in enumerate(data):
            for offset in range(8):
                if not bits>>offset&1:
                    continue
                w = 8*byte+offset
                v = (2*w)&mask
                for y in (v,v+1):
                    assert (simple and y==w) or not data[y//8]>>(y%8)&1
        checked = 0
        for a in range(2**p):
            for c in range(a%2,2**p,2):
                if c==a:
                    continue
                w=(a<<(2*p-1))|(c<<(p-1))|(a>>1)
                y=(2*w+(a%2))&mask
                assert bool(data[w//8]>>(w%8)&1) != bool(data[y//8]>>(y%8)&1)
                checked += 1
        print(f'full {"simple" if simple else "loop-retained"} size {bound-int(not simple)}, '
              f'every shift verified, {checked} forbidden pairs checked.',flush=True)


if __name__=='__main__':
    check()
