"""Construct permutations with prescribed cyclic reciprocal sums modulo p².

For every prime p >= 11, every residue is attainable with any two prescribed
distinct final entries. The default final entries are p-2,p-1 as in A346387.

Examples:
    python3 construct.py 283 529 --ends 19 7
    python3 construct.py --check-finite
"""

from __future__ import annotations

import argparse
import json
from itertools import chain, combinations, permutations
from math import isqrt


LARGE_START = 283
THREE_INTERVALS_START = 59


def is_prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def terminal_pair(p, ends=None):
    ends = tuple(ends) if ends is not None else (p - 2, p - 1)
    if len(ends) != 2 or ends[0] == ends[1] or not all(1 <= x < p for x in ends):
        raise ValueError("the final entries must be two distinct integers in 1..p-1")
    return ends


def cyclic_sum(order, p):
    modulus = p * p
    inverses = [pow(value, -1, modulus) for value in order]
    return sum(x * y for x, y in zip(inverses, inverses[1:] + inverses[:1])) % modulus


def verify(order, p, target=0, ends=None):
    return (
        len(order) == p - 1
        and set(order) == set(range(1, p))
        and tuple(order[-2:]) == terminal_pair(p, ends)
        and cyclic_sum(order, p) == target % (p * p)
    )


def high_blocks(p, weight, forbidden):
    # With a-d = c-b = u, the pair of middle swaps changes the sum by
    # -p*u²*(a+b+c+d). The choice of u excludes weight = 0, ±2u³ mod p,
    # the only cases of an identity between a label and its negative.
    u = 2 if weight % p in (2, p - 2) else 1
    s = (-weight * pow(u * u, -1, p) - 2 * u) * pow(2, -1, p) % p
    for t in range(p):
        a, b, c, d = (t + u) % p, (s - t) % p, (s - t + u) % p, t
        first = [a, b, c, d]
        second = [(-z) % p for z in (a, c, b, d)]
        labels = set(first + second)
        if len(labels) == 8 and labels.isdisjoint(forbidden):
            return first, second
    raise AssertionError("high-switch placement failed")


def low_block(p, weight, forbidden):
    # Choose the free pairs a-d = 1 and c-b = weight independently.
    for d in range(p):
        a = (d + 1) % p
        if d not in forbidden and a not in forbidden:
            break
    else:
        raise AssertionError("first low-switch pair could not be placed")
    for b in range(p):
        c = (b + weight) % p
        if b not in forbidden and c not in forbidden and {b, c}.isdisjoint((a, d)):
            return [a, b, c, d]
    raise AssertionError("second low-switch pair could not be placed")


def swap_middle(block):
    block[1], block[2] = block[2], block[1]


def large_witness(p, target=0, ends=None):
    """Construct both base-p digits using disjoint blocks, for primes p >= 283."""
    if p < LARGE_START:
        raise ValueError("use a finite witness for primes below 283")
    ends = terminal_pair(p, ends)
    terminal_labels = [pow(value, -1, p) for value in ends]
    forbidden = {0, *terminal_labels, *((-x) % p for x in terminal_labels)}
    weights = [1 << j for j in range((p - 1).bit_length())]
    highs, lows = [], []
    for weight in weights:
        first, second = high_blocks(p, weight, forbidden)
        forbidden.update(first + second)
        highs.append((first, second))
    for weight in weights:
        block = low_block(p, weight, forbidden)
        forbidden.update(block)
        lows.append(block)

    blocks = list(chain.from_iterable(highs)) + lows
    used = set(chain.from_iterable(blocks)).union(terminal_labels)
    remaining = [v for v in range(1, p) if v not in used]

    def current_order():
        # An actual entry is the canonical inverse mod p of its label.
        labels = chain(chain.from_iterable(blocks), remaining, terminal_labels)
        return [pow(x, -1, p) for x in labels]

    target %= p * p
    low_target = (target - cyclic_sum(current_order(), p)) % p
    for j, block in enumerate(lows):
        if low_target & (1 << j):
            swap_middle(block)
    lifted = cyclic_sum(current_order(), p)
    if (target - lifted) % p:
        raise AssertionError("low switches missed the requested residue modulo p")
    high_target = ((target - lifted) // p) % p
    for j, (first, second) in enumerate(highs):
        if high_target & (1 << j):
            swap_middle(first)
            swap_middle(second)
    return current_order()


def rotate(bits, offset, modulus, mask):
    """Translate a residue bitset by offset, wrapping around at modulus."""
    return ((bits << offset) | (bits >> (modulus - offset))) & mask


class FiniteCertificate:
    """Exact subset-sum calculation for independent permutations of short blocks."""

    def __init__(self, p):
        self.p = p
        self.modulus = p * p
        self.mask = (1 << self.modulus) - 1
        self.vertices = tuple(range(1, p))
        self.inverses = [0] + [pow(v, -1, self.modulus) for v in self.vertices]

    def block_cover(self, order, start, stop, record=False):
        """Changes attainable by reordering blocks of up to four in order[start:stop].

        Each fifth entry is fixed, so affected edges of consecutive blocks are
        disjoint. order[-1] supplies the left cyclic neighbor when start is zero.
        """
        reachable = 1  # Initially only change zero is possible.
        history = []
        for i in range(start, stop, 5):
            block = order[i:min(i + 4, stop)]
            if len(block) < 2:
                break
            left = order[i - 1]
            right = order[i + len(block)]

            def weight(entries):
                return sum(
                    self.inverses[x] * self.inverses[y]
                    for x, y in zip((left,) + entries, entries + (right,))
                )

            original = weight(block)
            choices = {(weight(q) - original) % self.modulus: q for q in permutations(block)}
            if record:
                history.append((i, reachable, choices))
            previous = reachable
            for delta in choices:
                reachable |= rotate(previous, delta, self.modulus, self.mask)
            if reachable == self.mask:
                break
        return reachable, history

    def intervals(self):
        n = len(self.vertices)
        return (self.vertices[:n // 3], self.vertices[n // 3:2 * n // 3],
                self.vertices[2 * n // 3:])

    def candidate_orders(self, ends):
        if self.p >= THREE_INTERVALS_START:
            # One third of the vertex set avoids both terminal entries. Its
            # endpoints are fixed, so all its changes survive in the full cycle.
            interval = next(group for group in self.intervals() if set(ends).isdisjoint(group))
            reserved = set(interval).union(ends)
            rest = tuple(x for x in self.vertices if x not in reserved)
            yield interval + rest + ends, 1, len(interval) - 1
            return

        free = tuple(x for x in self.vertices if x not in ends)
        for seed in range(len(free)):
            yield free[seed:] + free[:seed] + ends, 0, len(free)

    def pair_coverage(self, ends):
        """Return how many base permutations suffice to cover every target."""
        total = 0
        for count, (order, start, stop) in enumerate(self.candidate_orders(ends), 1):
            changes, _ = self.block_cover(order, start, stop)
            base = cyclic_sum(order, self.p)
            total |= rotate(changes, base, self.modulus, self.mask)
            if total == self.mask:
                return count
        raise AssertionError(f"incomplete finite certificate for p={self.p}, ends={ends}")

    def check_all_ends(self):
        if self.p >= THREE_INTERVALS_START:
            for interval in self.intervals():
                changes, _ = self.block_cover(interval, 1, len(interval) - 1)
                if changes != self.mask:
                    raise AssertionError(f"incomplete interval certificate for p={self.p}")
            return "three disjoint intervals"

        # Reversing a cycle reverses the final pair and preserves every edge weight.
        worst = max(self.pair_coverage(ends) for ends in combinations(self.vertices, 2))
        return f"every pair individually, at most {worst} base permutations per pair"

    def witness(self, target, ends):
        # Certificates for smaller primes use the increasing orientation of the pair.
        sorted_ends = tuple(sorted(ends))
        for order, start, stop in self.candidate_orders(sorted_ends):
            desired = (target - cyclic_sum(order, self.p)) % self.modulus
            changes, history = self.block_cover(order, start, stop, record=True)
            if not (changes >> desired) & 1:
                continue
            result = list(order)
            for i, previous, choices in reversed(history):
                for delta, replacement in choices.items():
                    prior = (desired - delta) % self.modulus
                    if (previous >> prior) & 1:
                        result[i:i + len(replacement)] = replacement
                        desired = prior
                        break
                else:
                    raise AssertionError("no predecessor for an attainable residue")
            if sorted_ends != ends:
                result = result[:-2][::-1] + list(ends)
            return result
        raise AssertionError(f"failed to recover target {target} for p={self.p}, ends={ends}")


def coverage(p, target=None, ends=None):
    """Check a specified pair in the finite range, or recover a target witness."""
    if not 11 <= p < LARGE_START:
        raise ValueError("the finite certificate covers primes from 11 to 281")
    ends = terminal_pair(p, ends)
    certificate = FiniteCertificate(p)
    if target is None:
        return certificate.pair_coverage(tuple(sorted(ends)))
    return certificate.witness(target % (p * p), ends)


def tiny_orders(p, ends):
    free = [x for x in range(1, p) if x not in ends]
    for prefix in permutations(free):
        yield list(prefix + ends)


def tiny(p, ends=None):
    return {cyclic_sum(order, p) for order in tiny_orders(p, terminal_pair(p, ends))}


def witness(p, target, ends=None):
    """Return a certified permutation or, at p=5 or 7, None for a missing target."""
    if not is_prime(p) or p < 5:
        raise ValueError("p must be a prime greater than 3")
    ends = terminal_pair(p, ends)
    target %= p * p
    if p < 11:
        return next((q for q in tiny_orders(p, ends) if cyclic_sum(q, p) == target), None)
    if p < LARGE_START:
        result = coverage(p, target, ends)
    else:
        result = large_witness(p, target, ends)
    if not verify(result, p, target, ends):
        raise AssertionError(f"incorrect witness for p={p}, target={target}, ends={ends}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int, nargs="?")
    parser.add_argument("target", type=int, nargs="?", default=0)
    parser.add_argument("--ends", type=int, nargs=2, metavar=("A", "B"),
                        help="prescribe the ordered final entries (default: p-2 p-1)")
    parser.add_argument("--check-finite", action="store_true",
                        help="certify every target and terminal pair at primes from 11 to 281")
    args = parser.parse_args()
    if args.check_finite:
        if args.prime is not None or args.ends is not None:
            parser.error("--check-finite checks all finite cases and takes no prime or endpoints")
        for p in (5, 7):
            print(f"p={p}: {len(tiny(p))} residues for Sun's final pair")
        for p in range(11, LARGE_START):
            if is_prime(p):
                certificate = FiniteCertificate(p)
                proof = certificate.check_all_ends()
                print(f"p={p}: all {p*p} residues for all final pairs ({proof})")
        return
    if args.prime is None:
        parser.error("supply a prime and optional target, or --check-finite")
    try:
        result = witness(args.prime, args.target, args.ends)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
