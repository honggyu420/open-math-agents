"""Exhaustive independent checks for the hereditary visible-maximum construction."""
import argparse
from functools import lru_cache

from check_long_gap_skeleton import wave
from check_prime_selector_three_runs import gaps
from skeleton_lift import chooser, coordinates, skeleton_key


def bit(m, key):
    e, ordinary = key[0], key[1:]
    maximum = max(ordinary)
    if 3*maximum > m:
        return wave(m, key)
    if e <= maximum+3:
        return ordinary.index(maximum) % 2
    return 1


def terminal(m, gs):
    largest = max(gs)
    if len(gs) == 1 or 3*largest > m:
        return True
    positions = [i for i, g in enumerate(gs) if g == largest]
    for i, a in enumerate(gs):
        j = (i+1) % len(gs)
        if a+gs[j] > largest+3 and any(q not in (i, j) for q in positions):
            return False
    if len(positions) == 1:
        return True
    return sum((b-a) % len(gs) % 2
               for a, b in zip(positions, positions[1:]+positions[:1])) == 1


def construction(m):
    @lru_cache(None)
    def admitted(sites):
        if not sites:
            return True
        gs = tuple(gaps(m, sites))
        if 3*max(gs) > m:
            return True
        if all(g % 2 for g in gs) and not terminal(m, gs):
            return False
        return all(admitted(sites[:i]+sites[i+1:]) for i in range(len(sites)))

    @lru_cache(None)
    def skeleton(key):
        if key[0] % 2 == 0:
            return bit(m, key)
        if len(key) == 1:
            return 0
        assert terminal(m, key)
        sites = coordinates(key)
        row = [bit(m, skeleton_key(m, sites[:i]+sites[i+1:])[0]) for i in range(len(sites))]
        doubles = [i for i, b in enumerate(row) if row[(i+1) % len(row)] == b]
        assert len(doubles) == 1
        i = doubles[0]
        return (i+row[i]) % len(row)

    return admitted, chooser(m, skeleton)


def path_bound(present):
    if all(present):
        return len(present)//2
    missing = present.index(0)
    run = total = 0
    for i in range(1, len(present)+1):
        if present[(missing+i) % len(present)]:
            run += 1
        else:
            total += (run+1)//2
            run = 0
    return total


def check(n):
    m = n+1
    admitted, choose = construction(m)

    @lru_cache(None)
    def value(sites):
        if not admitted(sites):
            return -1
        a = choose(sites)
        r = a-1
        if len(sites) > 1:
            for i, j in enumerate(sites):
                other = choose(sites[:i]+sites[i+1:])
                if j != a:
                    assert (a-j) % m % 2 == (other-j) % m % 2
                else:
                    wanted = 1-(other-j) % m % 2
                    if (a-r-1) % m % 2 != wanted:
                        r = a+1
                    assert (a-r-1) % m % 2 == wanted
        return (m-1-r-1) % m % 2

    present = bytearray(1 << n)
    simple, looped = bytearray(1 << n), bytearray(1 << n)
    for w in range(1 << n):
        sites = tuple(i for i in range(n-1) if (w >> (n-2-i)) & 3 == 2)
        if sites:
            b = value(sites)
            present[w] = b >= 0
            simple[w] = looped[w] = b == 1
        else:
            present[w] = 1
            looped[w] = bin(w).count("1") % 2
            simple[w] = 1-looped[w]
    for flags, loops in [(simple, False), (looped, True)]:
        for w, b in enumerate(flags):
            if b:
                for newbit in (0, 1):
                    other = (2*w+newbit) % (1 << n)
                    assert not flags[other] or (other == w and not loops)

    seen = bytearray(1 << m)
    for circle in range(1, (1 << m)-1):
        if seen[circle]:
            continue
        orbit = []
        x = circle
        while not seen[x]:
            seen[x] = 1
            orbit.append(x >> 1)
            x = (x >> 1) | ((x & 1) << (m-1))
        best = path_bound([present[w] for w in orbit])
        for flags in [simple, looped]:
            assert sum(flags[w] for w in orbit) == best, (m, circle)
    return sum(present), sum(simple), sum(looped)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="+")
    for n in parser.parse_args().orders:
        if n < 4 or n % 2:
            parser.error("choose an even word length at least four")
        print(f"n={n}: vertices, simple maximum, looped maximum:", *check(n), flush=True)
