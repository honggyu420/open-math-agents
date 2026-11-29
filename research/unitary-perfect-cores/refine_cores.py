"""Refine the unresolved core and residue pairs printed by certify_cores.py.

Run this script alongside the two certificate modules and results.txt.
A failed bound or an exhausted state budget leaves the residue unresolved.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, prod
from pathlib import Path

from certify_3025 import (
    CUTOFF, LOWER, could_be_prime, path_bound, telescope,
)
from certify_cores import core_shift, factor, finite_completion


STATE_LIMIT = 6000


def can_divide_seed(p, residue, period, period_primes):
    """For odd prime p, decide whether p divides 2^a+1 in this progression.

    Strip the excess 2- and period-prime factors from p-1 using Fermat's
    theorem. The result is ord_p(2) times an odd number coprime to period,
    so it gives the same half-order congruence on exponents.
    """
    multiple = p - 1
    for q in period_primes:
        while multiple % q == 0 and pow(2, multiple // q, p) == 1:
            multiple //= q
    return multiple % 2 == 0 and (residue - multiple // 2) % gcd(multiple, period) == 0


def root_divisors(capacities, horizon):
    """Enumerate allowed odd parts d of p+1 with 2*d <= horizon+1."""
    divisors = [(1, ())]
    for q, count in sorted(Counter(capacities).items()):
        for d, used in list(divisors):
            power = d
            for e in range(1, count + 1):
                power *= q
                if 2 * power > horizon + 1:
                    break
                divisors.append((power, used + (q,) * e))
    return divisors


def packed_paths(counts, choices, large_path):
    """Maximize root products subject to every odd-prime capacity.

    Unused units may each start a separate root beyond the horizon. A
    finite root replaces all of its reserved large-path factors by its
    own path bound; only replacements increasing the product are needed.
    """
    primes = tuple(counts)
    capacity = tuple(counts[q] for q in primes)
    fallback = large_path ** sum(capacity)
    gains = {(0,) * len(primes): Fraction(1)}
    for used, bounds in choices.items():
        usage = Counter(used)
        vector = tuple(usage[q] for q in primes)
        copies = min(counts[q] // e for q, e in usage.items())
        baseline = large_path ** len(used)
        # A packing can choose at most 'copies' distinct roots from this
        # group, so keeping its highest path bounds is exact.
        improvements = [x / baseline for x in sorted(bounds, reverse=True)[:copies]
                        if x > baseline]
        if not improvements:
            continue
        previous = list(gains.items())
        repeat_gain = Fraction(1)
        for k, improvement in enumerate(improvements, start=1):
            repeat_gain *= improvement
            for available, gain in previous:
                key = tuple(a + k * b for a, b in zip(available, vector))
                if all(x <= limit for x, limit in zip(key, capacity)):
                    value = gain * repeat_gain
                    if value > gains.get(key, 0):
                        gains[key] = value
    return fallback * max(gains.values())


def forced_support(core, residue, period, unique_seed, reject_nonbinary):
    """Charge fixed core shifts and the common part of all binary seeds."""
    capacity = Counter(core)
    forced = set()

    def consume(p, e, binary_source=False):
        if p == 2:
            return True
        if reject_nonbinary and unique_seed and not binary_source and p % 3 == 2 and p not in core:
            # This simple p would be the only such prime (3 divides p+1).
            # It must be supplied by the binary seed, and cannot be used twice.
            return False
        if p not in core and p not in forced:
            forced.add(p)
            capacity[p] = 1
            if any(not consume(q, v) for q, v in factor(p + 1)):
                return False
        capacity[p] -= e
        return capacity[p] >= 0

    shift = core_shift(core.items())
    common = gcd(2**residue + 1, 2**period - 1)
    for n, from_binary in ((shift, False), (common, True)):
        for p, e in factor(n):
            if not consume(p, e, from_binary):
                return None
    if unique_seed and 3 not in forced:
        # The seed supplies a simple prime 2 mod 3, whose shift uses 3.
        # Reserve the prime 3 here, and charge that shift when its prime is chosen.
        forced.add(3)
        capacity[3] = 1
    return shift, forced, tuple(sorted(capacity.elements()))


def excludes_class(c, residue, period, *, cutoff=CUTOFF, lower=LOWER,
                   state_limit=STATE_LIMIT, exact_seed_order=True, accelerated=False, packed=False):
    """Exclude a residue class for a >= lower; return (excluded, states)."""
    if cutoff < 2 or lower < 1 or period < 1 or state_limit < 1:
        raise ValueError("cutoff >= 2 and positive lower, period, state_limit are required")
    residue %= period
    core = dict(factor(c))
    horizon = 32 * cutoff
    binary_bound = Fraction(2**lower + 1, 2**lower)
    first_large_exponent = (horizon + 1).bit_length()
    mersenne_tail = 1 / (1 - Fraction(4, 2**first_large_exponent - 2))
    large_path = telescope(horizon + 1)
    period_primes = tuple(q for q, _ in factor(2 * period))

    @lru_cache(maxsize=8192)
    def seed_candidate(p):
        if exact_seed_order:
            return can_divide_seed(p, residue, period, period_primes)
        return p % 8 == 1

    # An even exponent makes 2^a+1 equal 2 mod 3. If no compatible core
    # prime accounts for this, a simple prime 2 mod 3 must divide the seed.
    # In the baseline run use only the weaker 1-mod-8 test for 4|a.
    step = 2 if exact_seed_order else 4
    unique_seed = (period % step == 0 and residue % step == 0 and 3 not in core
                   and all(q % 3 != 2 or not seed_candidate(q) for q in core))
    initial = forced_support(core, residue, period, unique_seed, exact_seed_order)
    if initial is None:
        return True, 0
    shift, forced, capacities = initial
    unavailable = forced.union(core)
    ratio = Fraction(shift, c) * prod(Fraction(p + 1, p) for p in forced)
    states = 0

    @lru_cache(maxsize=512)
    def roots_for(cap):
        roots = []
        # p+1 is 2^j times one divisor of the remaining odd capacity.
        for odd_part, used in root_divisors(cap, horizon):
            power = 2 * odd_part
            while power <= horizon + 1:
                p = power - 1
                if (p not in unavailable and could_be_prime(p)
                        and (not unique_seed or p % 3 != 2 or seed_candidate(p))):
                    roots.append((p, used))
                power *= 2
        return sorted(roots)

    def below_target(scanned, cap, roots, odd_ratio):
        counts = Counter(cap)
        options = {q: [] for q in counts}
        binary = binary_bound
        if packed:
            # The denominator of the reduced odd ratio is odd. Its numerator
            # retains every factor of two in the selected shifted components.
            forced_lower = (odd_ratio.numerator & -odd_ratio.numerator).bit_length() - 2
            if forced_lower > lower:
                binary = Fraction(2**forced_lower + 1, 2**forced_lower)
        fixed = odd_ratio * binary * mersenne_tail
        packable = packed and prod(n+1 for n in counts.values()) <= 2048
        groups = {}
        # An unscanned 3 may itself become a Mersenne root. Once it is
        # scanned, any capacity to use it must be recorded explicitly in cap.
        three_free = 3 in cap or (scanned < 3 and 3 not in unavailable)
        for p, used in roots:
            if p <= scanned:
                continue
            if packed and unique_seed and p % 3 == 2:
                bound = Fraction(p + 1, p)  # The exceptional prime is terminal.
            else:
                bound = path_bound(p, three_free)
            if used:
                # Each distinct root charged here uses a unit of this prime.
                options[used[0]].append(bound)
                if packable:
                    groups.setdefault(used, []).append(bound)
            else:
                fixed *= bound
        upper = fixed
        for q, count in counts.items():
            choices = options[q] + [large_path] * count
            upper *= prod(sorted(choices, reverse=True)[:count])
        if upper < 2:
            return True
        return packable and fixed * packed_paths(counts, groups, large_path) < 2

    def visit(scanned, cap, odd_ratio):
        nonlocal states
        states += 1
        if states > state_limit:
            return False
        if odd_ratio >= 2:
            return True
        if packed:
            # Any smaller next prime would make the odd abundancy alone
            # at least two. The binary component is strictly greater than one.
            numerator, denominator = odd_ratio.as_integer_ratio()
            scanned = max(scanned, numerator // (2 * denominator - numerator))
        if states % 1024 == 0:
            for helper in (path_bound, could_be_prime):
                if helper.cache_info().currsize > 100_000:
                    helper.cache_clear()
        roots = roots_for(cap)
        if below_target(scanned, cap, roots, odd_ratio):
            return True
        # Branch in which no further prime at or below CUTOFF is selected.
        if not below_target(cutoff, cap, roots, odd_ratio):
            return False
        candidates = [(p, used) for p, used in roots if scanned < p <= cutoff]
        final_root = cutoff
        if accelerated:
            # A successful bound at b covers every extension whose smallest
            # new root is strictly greater than b. Keep the branch at b.
            lo, hi = 0, len(candidates)
            while lo < hi:
                mid = (lo + hi) // 2
                b = candidates[mid][0]
                if below_target(b, cap, roots, odd_ratio):
                    final_root = b
                    hi = mid
                else:
                    lo = mid + 1
        for p, used in candidates:
            if p > final_root:
                break
            remaining = list(cap)
            for q in used:
                remaining.remove(q)
            # The one simple prime 2 mod 3 is supplied by the binary seed,
            # so it has no remaining capacity for another shifted factor.
            if not (unique_seed and p % 3 == 2):
                remaining.append(p)
            if not visit(p, tuple(sorted(remaining)), odd_ratio * Fraction(p + 1, p)):
                return False
        return True

    try:
        excluded = visit(2, capacities, ratio)
        return excluded, states
    finally:
        for helper in (roots_for, seed_candidate, path_bound, could_be_prime):
            helper.cache_clear()


def read_frontier(path):
    frontier = {}
    marker = ' unresolved residues modulo 60:'
    for line in path.read_text().splitlines():
        if marker in line:
            c, values = line.split(marker)
            frontier[int(c)] = tuple(map(int, values.split()))
    if not frontier:
        raise ValueError(f'No frontier entries in {path}')
    return frontier


def main():
    frontier = read_frontier(Path(__file__).with_name('results.txt'))
    solutions = []
    survivors = []
    for c, residues in frontier.items():
        # Include all exponents in the new finite range, independently of the
        # exclusions already recorded in results.txt.
        for a in range(16, LOWER):
            n = finite_completion(c, a)
            if n is not None:
                solutions.append((c, a, n))
        coarse_excluded = set()
        states = 0
        for r in sorted({x % 4 for x in residues}):
            excluded, visits = excludes_class(c, r, 4, exact_seed_order=False)
            states += visits
            if excluded:
                coarse_excluded.add(r)
        remaining = []
        for r in residues:
            if r % 4 in coarse_excluded:
                continue
            excluded, visits = excludes_class(c, r, 60, exact_seed_order=False)
            states += visits
            if not excluded:
                remaining.append(r)
        if remaining:
            survivors.append(c)
        print(f'{c}  states={states}  surviving residues mod 60={remaining}', flush=True)
    print(f'Frontier cores checked: {len(frontier)}')
    print(f'Solutions with 16 <= a < {LOWER}: {solutions}')
    print(f'Additional full exclusions: {len(frontier) - len(survivors)}')
    print(f'Cores still open for a >= {LOWER}: {len(survivors)} {survivors}')


if __name__ == '__main__':
    main()
