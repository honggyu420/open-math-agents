"""Replay compact sharp-phase certificates on all three-block exceptional necklaces."""
import gzip
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(p):
    m = 3*p
    n = m-1
    cmask, wmask = 2**m-1, 2**n-1
    data = gzip.decompress((ROOT / f'forest-three-block-phases-{m}.bin.gz').read_bytes())
    assert len(data) == 2**(2*p-2)
    flags = {}
    k = 0
    for a in range(2**p):
        base = (a<<(2*p)) | (a<<p) | a
        for width in range(1,p):
            for mid in range(1 << max(0,width-2)):
                h = data[k]
                k += 1
                assert 0 <= h < m
                assert not all((s-h-p-1)%m < p-1 for s in (0,width-1))
                s = 1 if width==1 else (1<<(width-1)) | (mid<<1) | 1
                x = base ^ (s<<(m-width))
                for i in range(m):
                    w = x&wmask
                    b = (i-h-1)%m%2
                    assert flags.setdefault(w,b) == b
                    x = ((2*x)&cmask) | (x>>(m-1))
    chosen = {w for w,b in flags.items() if b}
    for w in chosen:
        assert (2*w)&wmask not in chosen and (2*w+1)&wmask not in chosen
    print(f'm={m}: all {len(data)} exceptional necklaces sharp without forbidden holes, '
          f'{len(chosen)} selected of {len(flags)} touched words.')


def check_fifteen():
    n, p = 14, 5
    data = (ROOT.parent / 'certificates' / 'binary-14.bits').read_bytes()
    chosen = {w for w in range(2**n) if data[w//8]>>(w%8)&1}
    for simple in (True,False):
        if not simple:
            chosen.symmetric_difference_update({((1<<t)-1)<<(n-t) for t in range(n+1)})
        assert len(chosen) == 7644+simple
        for w in chosen:
            for v in (2*w%2**n,(2*w+1)%2**n):
                assert (simple and v==w) or v not in chosen
        for a in range(2**p):
            for c in range(a%2,2**p,2):
                if a!=c:
                    w=(a<<(2*p-1))|(c<<(p-1))|(a>>1)
                    v=(2*w+a%2)%2**n
                    assert (w in chosen)!=(v in chosen)
    print('m=15: both full binary optima avoid all 480 forbidden holes.')


if __name__ == '__main__':
    check_fifteen()
    for factor in (7,9):
        check(factor)
