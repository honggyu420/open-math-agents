"""Replay the positive and negative unrestricted alignment results at m=9."""
import argparse
from functools import lru_cache
from itertools import permutations, product
import json
from pathlib import Path

from check_primitive_decoration_obstruction import period, rotate


def choices(circle, rank, ties):
    result = set()
    for a in range(3):
        y = rotate(circle, a)
        blocks = [int(y[i:i+3],2) for i in (0,3,6)]
        upper = [rank[b//2] for b in blocks]
        for tie in ties:
            colors = [int(upper[(j+1)%3] > upper[(j+2)%3])
                      if upper[(j+1)%3] != upper[(j+2)%3]
                      else (blocks[(j+1)%3] % 2)^tie for j in range(3)]
            for invert, right in product((0,1),repeat=2):
                cs = [v^invert for v in colors]
                trace = [cs[i//3]^(i%3%2) for i in range(9)]
                for j in range(3):
                    if cs[j] == cs[(j+1)%3] == 1:
                        trace[((j+1)*3-1+right)%9] = 0
                trace = tuple(rotate(trace,-a))
                if period(trace) == period(circle):
                    result.add(trace[:period(circle)])
    return result


def row(circle, rank, ties):
    words = [int(rotate(circle,i)[1:],2) for i in range(period(circle))]
    return (words, choices(circle,rank,ties))


def solve(rows):
    # Each phase pins every binary window of its necklace. Filter phases by
    # forced bit domains and branch on a remaining shared window if needed.
    clause = []
    for ws, opts in rows:
        mask = sum(1 << w for w in ws)
        ones = [sum(1 << w for w,v in zip(ws,o) if v) for o in opts]
        clause.append((mask,ones))
    visited = 0
    def search(one,zero):
        nonlocal visited
        visited += 1
        best = None
        while True:
            prev = (one,zero)
            best = None
            for mask, phases in clause:
                yes = one & mask
                opts = [v for v in phases if v&zero == 0 and v&yes == yes]
                if not opts:
                    return False
                all1, any1 = mask, 0
                for v in opts:
                    all1 &= v
                    any1 |= v
                one |= all1
                zero |= mask^any1
                if len(opts)>1 and (best is None or len(opts)<len(best[1])):
                    best = (mask,opts)
            if (one,zero) == prev:
                break
        if best is None:
            return True
        mask,opts = best
        return any(search(one|v,zero|(mask^v)) for v in opts)
    return search(0,0),visited


def main(classify):
    cert = json.loads(Path(__file__).with_name('forest-alignment-gluing-9.json').read_text())
    core = [row(x,(0,1,2,3),(0,1)) for x in cert['natural_rank_core']]
    sat,nodes = solve(core)
    assert not sat
    print(f'Natural prefix rank fails on {len(core)} necklaces; verified in {nodes} branches.')
    circles = []
    for i in range(1,511):
        x = format(i,'09b')
        if x == min(rotate(x,j) for j in range(9)):
            circles.append(x)
    for k, name in enumerate(('looped','simple')):
        packed = bytes.fromhex(cert[name])
        selected = {w for w in range(256) if packed[w//8] >> (w%8) & 1}
        assert len(selected) == 113+k
        for w in selected:
            for v in (2*w%256,(2*w+1)%256):
                assert (k and v==w) or v not in selected
        for x in circles:
            ws,opts = row(x,(0,1,3,2),(0,) if k==0 else (0,1))
            assert tuple(int(w in selected) for w in ws) in opts
        print(f'Gray rank realizes the {name} bound, {len(selected)} words.')
    if classify:
        for v in (0,1):
            count = 0
            for rank in permutations(range(4)):
                rows = [row(x,rank,(0,1)) for x in circles]
                rows += [([0],[(v,)]),([255],[(v,)])]
                count += solve(rows)[0]
            assert count == (10 if v==0 else 8)
            print(f'{count}/24 ranks can glue with constants pinned to {v}.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--classify',action='store_true')
    main(parser.parse_args().classify)
