"""Verify the long-gap family against binary words, all shifts, and the coefficient count."""
import argparse
from fractions import Fraction
from functools import lru_cache

from check_prime_selector_three_runs import gaps
from skeleton_lift import chooser, coordinates, skeleton_key


def wave(m, gap_tuple):
    ordinary = gap_tuple[1:]
    t = len(ordinary) // 2
    distances = [abs(i-t) for i, g in enumerate(ordinary) if 3*g > m]
    return (t-min(distances)) % 2 if distances else 1


def selector(m):
    @lru_cache(None)
    def skeleton(gap_tuple):
        assert 3*max(gap_tuple) > m
        if gap_tuple[0] % 2 == 0:
            return wave(m, gap_tuple)
        sites = coordinates(gap_tuple)
        if len(sites) == 1:
            return 0
        bits = [wave(m, skeleton_key(m, sites[:i]+sites[i+1:])[0])
                for i in range(len(sites))]
        doubles = [i for i in range(len(bits)) if bits[i] == bits[(i+1) % len(bits)]]
        assert len(doubles) == 1, (gap_tuple, bits)
        i = doubles[0]
        return (i+bits[i]) % len(bits)
    return chooser(m, skeleton)


def counts(m):
    limit = m//3

    def product(left, right):
        values = [0]*(m+1)
        for i, x in enumerate(left):
            if x:
                for j in range(m-i+1):
                    values[i+j] += x*right[j]
        return values

    all_gaps = [max(0, g-1) for g in range(m+1)]
    short = [x if i <= limit else 0 for i, x in enumerate(all_gaps)]
    adjacent = product(short, short)
    adjacent[:limit+1] = [0]*(limit+1)
    full = Fraction(0)
    boundary = 0
    short_power = all_power = [1]+[0]*m
    for k in range(1, m//2+1):
        boundary += sum(a*b for a, b in zip(adjacent, reversed(short_power)))
        all_power = product(all_power, all_gaps)
        short_power = product(short_power, short)
        full += Fraction(all_power[m]-short_power[m], k)
    assert full.denominator == 1
    full = full.numerator
    assert m*full % 2 == (m//2*full+boundary) % 2 == 0
    return full, boundary, 1+m*full//2+boundary, 1+(m//2*full+boundary)//2


def verify(n):
    m = n+1
    choose = selector(m)

    @lru_cache(None)
    def visible(sites):
        if 3*max(gaps(m, sites)) <= m:
            return None
        a = choose(sites)
        r = a-1
        if len(sites) > 1:
            for j in sites:
                b = choose(tuple(i for i in sites if i != j))
                if j != a:
                    assert (b-j) % m % 2 == (a-j) % m % 2
                else:
                    desired = 1-(b-j) % m % 2
                    if (a-r-1) % m % 2 != desired:
                        r = a+1
                    assert (a-r-1) % m % 2 == desired
        return (m-1-r-1) % m % 2

    bound = counts(m)
    members = [bytearray(1 << n) for _ in (0, 1)]
    vertices = 0
    for w in range(1 << n):
        sites = tuple(i for i in range(n-1) if (w >> (n-2-i)) & 3 == 2)
        if not sites:
            members[bin(w).count("1") % 2][w] = 1
            vertices += 1
        else:
            val = visible(sites)
            if val is not None:
                members[0][w] = members[1][w] = val
                vertices += 1
    assert vertices == bound[2]
    for looped, selected in enumerate(members):
        assert sum(selected) == bound[3]-looped
        for w, bit in enumerate(selected):
            if bit:
                for added in (0, 1):
                    other = (2*w+added) % (1 << n)
                    assert not selected[other] or (w == other and not looped)
    return bound


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="+")
    parser.add_argument("--counts-only", action="store_true", help="skip exponential graph enumeration")
    args = parser.parse_args()
    for n in args.orders:
        if n < 4 or n % 2:
            parser.error("choose an even word length at least four")
        answers = counts(n+1) if args.counts_only else verify(n)
        print(f"n={n}: F={answers[0]}, E={answers[1]}, vertices={answers[2]}, "
              f"simple alpha={answers[3]}, looped alpha={answers[3]-1}", flush=True)
