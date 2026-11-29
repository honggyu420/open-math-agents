"""Construct and independently verify optimal independent sets for odd-order de Bruijn graphs.

Word x is encoded as a base-q integer with its first letter most significant.
The construction uses exact integer arithmetic for all comparisons. The final
membership certificate can be independently checked without evaluating the construction.
"""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path


def chebyshev_value_sign(degree, x):
    """Sign of U_degree(x/2) at a rational x, using integer arithmetic."""
    a, b = x.numerator, x.denominator
    prev, curr = 0, 1
    for _ in range(degree):
        prev, curr = curr, a * curr - b * b * prev
    return (curr > 0) - (curr < 0)


def sine_weights(n, q):
    """Scaled integer approximations with certified error <2 per coefficient.

    For x = -2 cos(pi/n), sin(j theta)/sin(theta) = U_(j-1)(x/2),
    theta = pi - pi/n. The smallest root of U_(n-1)(x/2) is bracketed
    by -2 and -2 + 16/n². A nonzero integer score is separated from zero
    by its algebraic norm; see odd-proof.md.
    """
    bound = (q - 1) * n * (n - 1) // 2
    scale = 16 * q * n * bound**n
    lo, hi = Fraction(-2), Fraction(-2) + Fraction(16, n * n)
    while (hi - lo) * scale * 4**n >= 1:
        mid = (lo + hi) / 2
        direction = (-1)**(n - 1) * chebyshev_value_sign(n - 1, mid)
        if direction > 0:
            lo = mid
        elif direction < 0:
            hi = mid
        else:
            lo = hi = mid

    x = (lo + hi) / 2
    prev, curr = Fraction(0), Fraction(1)
    weights = []
    for _ in range(1, n):
        weights.append((scale * curr).__floor__())
        prev, curr = curr, x * curr - prev
    return weights, 2 * (q - 1) * (n - 1)


def generate(n, q):
    """Return the independent set as one byte per length-n word."""
    if n < 1 or n % 2 != 1 or q < 2:
        raise ValueError("n must be a positive odd integer and q at least 2")
    if n == 1:
        return bytearray([1] + [0] * (q - 1))
    weights, tolerance = sine_weights(n, q)
    scores = [0]
    for w in weights:
        scores = [s + letter * w for s in scores for letter in range(q)]
    signs = [(a > tolerance) - (a < -tolerance) for a in scores]
    cut = bytearray(s > 0 for s in signs)
    total, mod = q ** n, q ** (n - 1)
    # A zero-score rotation orbit is a directed cycle with a unique outgoing
    # and incoming zero-score edge at every participating prefix.
    seen = bytearray(total)
    for start in range(total):
        if seen[start]:
            continue
        word = start
        zero_orbit = signs[word // q] == signs[word % mod] == 0
        parity = 0
        while not seen[word]:
            seen[word] = 1
            if zero_orbit:
                cut[word % mod] = parity
                parity ^= 1
            word = (word % mod) * q + word // mod
    chosen = bytearray(cut[x // q] == 0 and cut[x % mod] == 1 for x in range(total))
    chosen[0] = 1
    return chosen


def verify(n, q, chosen):
    """Check all shift edges, constant words, and size using Burnside's lemma."""
    size = q**n
    if len(chosen) != size or any(x not in (0, 1) for x in chosen):
        raise ValueError("invalid membership array")
    tail_modulus = size // q
    for x, member in enumerate(chosen):
        if not member:
            continue
        shift = (x % tail_modulus) * q
        for y in range(shift, shift + q):
            if x != y and chosen[y]:
                raise ValueError(f"adjacent selected words {x}, {y}")
    constants = [j * (size - 1) // (q - 1) for j in range(q)]
    if [s for s in constants if chosen[s]] != [0]:
        raise ValueError("expected exactly the constant zero word")
    necklaces = sum(q**gcd(n, i) for i in range(n)) // n
    count = sum(chosen)
    if 2 * (count - 1) != size - necklaces:
        raise ValueError(f"incorrect cardinality {count} for {necklaces} necklaces")
    return count, necklaces


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    parser.add_argument("alphabet", type=int, nargs="?", default=2)
    parser.add_argument("--save", type=Path, help="write one byte per word, in lexicographic order")
    parser.add_argument("--verify", type=Path, help="check an existing membership file")
    args = parser.parse_args()
    result = args.verify.read_bytes() if args.verify else generate(args.order, args.alphabet)
    count, necklaces = verify(args.order, args.alphabet, result)
    if args.save:
        args.save.write_bytes(result)
    print(f"n={args.order} q={args.alphabet} size={count} necklaces={necklaces} "
          f"sha256={sha256(result).hexdigest()}")
