"""Replay the shared six-point endpoint permissions on every pure seven necklace."""
import gzip
from itertools import accumulate, combinations
from math import comb
from pathlib import Path

from check_prime_selector_five_table import classify


def pure_circles(m):
    excess = (m-21)//2
    for bars in combinations(range(excess+6),6):
        gaps = tuple(3+2*(b-a-1) for a,b in zip((-1,)+bars,bars+(excess+6,)))
        if all(gaps <= gaps[i:]+gaps[:i] for i in range(1,7)):
            yield (0, *list(accumulate(gaps))[:-1])


def lower_choices(m, marks):
    """Derive eligible choices from the actual six-mark geometry."""
    result = []
    for j in range(len(marks)):
        right = marks[(j+1)%7]
        offsets = sorted((v-right)%m for i,v in enumerate(marks) if i!=j)
        five = tuple(offsets[:5])
        main = five[classify(m,five)]
        preceding = offsets[-1]
        replacement = tuple(offsets[1:])
        # Distance from right to the old prefix is odd, since the p->q gap is
        # even. The new five winner must have that same odd distance from right.
        switched = main == 0 and replacement[classify(m,replacement)]%2 == 1
        # Sort the shared variable keys as gap tuples, starting at the even gap.
        key = (m-preceding, *(b-a for a,b in zip(offsets,offsets[1:])))
        result.append(((right+main)%m, (right+preceding)%m, key if switched else None))
    return result


def verify():
    m = 67
    path = Path(__file__).resolve().parent/"seven-switches-66.bin.gz"
    payload = gzip.decompress(path.read_bytes())
    keys = set()
    for marks in pure_circles(m):
        keys.update(key for _,_,key in lower_choices(m,marks) if key is not None)
    assert len(payload) == (len(keys)+7)//8
    assert len(keys)%8 == 0 or payload[-1] >> (len(keys)%8) == 0
    permissions = {key for j,key in enumerate(sorted(keys)) if payload[j//8]>>(j%8)&1}
    count = 0
    for marks in pure_circles(m):
        lower = [p if key in permissions else q for q,p,key in lower_choices(m,marks)]
        winners = [a for a in marks if all(a==j or (a-j)%m%2 == (b-j)%m%2
                                           for j,b in zip(marks,lower))]
        assert len(winners)==1,(marks,lower,winners)
        count += 1
    assert count==comb((m-9)//2,6)//7
    vertices = sum(comb(m,2*j+1) for j in range(8))
    looped,remainder = divmod(((m-1)//2)*sum(comb(m,2*j) for j in range(1,8))+8*comb(m,16),m)
    assert remainder==0
    print(f"m={m}, {count} pure seven circles, {len(keys)} eligible lower rotation classes, "
          f"{len(permissions)} flipped. At most seven descents: {vertices} vertices, "
          f"maximum {looped+1} simple, {looped} with loops.")


if __name__=="__main__":
    verify()
