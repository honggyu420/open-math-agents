"""Prove that two selected boundary words cannot coexist in a sharp full order-10 set."""
from check_five_boundary import construct


def rotations(word):
    return [word[i:] + word[:i] for i in range(len(word))]


def check():
    n = 10
    fixed_words = {int('0010011000', 2), int('0100100001', 2)}
    assert fixed_words <= construct(n)[0]
    # Every nonconstant 11-necklace is primitive. In cyclic order each legal
    # five-word set is a rotation of the same independent pattern.
    cycles = []
    for x in range(1, (1 << (n+1)) - 1):
        word = format(x, '011b')
        orbit = rotations(word)
        if word == min(orbit):
            cycles.append([int(v[:n], 2) for v in orbit])
    patterns = rotations((0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0))
    forced = {v: 1 for v in fixed_words | {0, (1 << n)-1}}
    while True:
        previous = len(forced)
        for cycle in cycles:
            active = [p for p in patterns
                      if all(x not in forced or forced[x] == y for x, y in zip(cycle, p))]
            if not active:
                print('No legal rotation remains:', [format(x, '010b') for x in cycle])
                return
            for i, x in enumerate(cycle):
                if all(p[i] == active[0][i] for p in active):
                    forced[x] = active[0][i]
        if previous == len(forced):
            raise RuntimeError('did not obtain a contradiction')


if __name__ == '__main__':
    check()
