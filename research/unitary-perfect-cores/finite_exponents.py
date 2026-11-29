"""Fixed binary exponents using factorizations certified by Lucas's criterion."""

from functools import cache
from itertools import count
from math import gcd, prod

from certify_3025 import could_be_prime
from certify_cores import factor as trial_factor


def split_composite(n):
    for p in (2, 3, 5, 7, 11):
        if n % p == 0:
            return p
    for c in count(1):
        x = y = 2
        d = 1
        while d == 1:
            x = (x*x+c) % n
            y = (y*y+c) % n
            y = (y*y+c) % n
            d = gcd(x-y, n)
        if d != n:
            return d


@cache
def certified_factors(n):
    if n < 2:
        return ()
    if n < 10**7:
        return tuple(p for p, e in trial_factor(n) for _ in range(e))
    if could_be_prime(n):
        divisors = set(certified_factors(n-1))
        # At a prime, some primitive root satisfies all of these checks.
        # No positive answer relies on a probable-prime test.
        for g in range(2, min(n, 1000)):
            if pow(g, n-1, n) != 1:
                break
            if all(gcd(pow(g, (n-1)//q, n)-1, n) == 1 for q in divisors):
                return (n,)
        else:
            raise ArithmeticError(f"no Lucas witness found for {n}")
    d = split_composite(n)
    assert 1 < d < n and n % d == 0
    return certified_factors(d) + certified_factors(n//d)


def completion(c, a):
    core = dict(trial_factor(c))
    shift = prod(q**e + 1 for q, e in core.items())
    binary = 2**a + 1
    pending = list(certified_factors(shift) + certified_factors(binary))
    tail = set()
    while pending:
        q = pending.pop()
        if q == 2 or q in core or q in tail:
            continue
        tail.add(q)
        pending.extend(certified_factors(q+1))
    n = 2**a * c * prod(tail)
    if binary * shift * prod(p+1 for p in tail) == 2*n:
        return n
    return None


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upper", type=int, default=80)
    parser.add_argument("cores", nargs="+", type=int)
    args = parser.parse_args()
    for c in args.cores:
        solutions = [(a, n) for a in range(1, args.upper+1)
                     if (n := completion(c, a)) is not None]
        print(c, solutions, flush=True)
