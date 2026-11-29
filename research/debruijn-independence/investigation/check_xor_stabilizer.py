"""Verify XOR disagreement bounds directly from the forced ordered words."""

import argparse
from itertools import product


def hadamard(values):
    width = 1
    while width < len(values):
        for start in range(0, len(values), 2 * width):
            for i in range(start, start + width):
                left, right = values[i], values[i + width]
                values[i] = left + right
                values[i + width] = left - right
        width *= 2


def verify(n):
    if n < 4 or n % 2:
        raise ValueError("order must be even and at least four")
    half = n // 2
    size = 1 << n
    mask = size - 1
    included = [0] * size
    excluded = [0] * size
    exceptions = {int("00" * i + "01" + "11" * (half - i - 1), 2)
                  for i in range(half)}
    for pairs in product(("00", "01", "11"), repeat=half):
        word = int("".join(pairs), 2)
        if word in exceptions:
            continue
        included[word] = 1
        for bit in (0, 1):
            successor = ((word << 1) & mask) | bit
            predecessor = (bit << (n - 1)) | (word >> 1)
            for neighbor in (successor, predecessor):
                if neighbor != word:
                    excluded[neighbor] = 1
    assert all(not (a and b) for a, b in zip(included, excluded))

    hadamard(included)
    hadamard(excluded)
    counts = [a * b for a, b in zip(included, excluded)]
    hadamard(counts)
    assert all(count % size == 0 for count in counts)
    counts = [count // size for count in counts]
    assert counts[0] == 0
    fib = [0, 1]
    for _ in range(n + 1):
        fib.append(fib[-2] + fib[-1])
    even_sites = int("01" * half, 2)
    for shift in range(1, size):
        even = bin(shift & even_sites).count("1")
        odd = bin(shift & (mask ^ even_sites)).count("1")
        assert counts[shift] >= max(half + 1, (1 << max(even, odd)) - 2,
                                    fib[even + odd + 2] - n - 1)
        for j in range(2, n):
            if shift & (1 << (n - j)):
                assert counts[shift] >= (j - 1) * (n - j)
    assert counts[mask] == fib[n + 2] - n - 1
    for shift in (1, 1 << (n - 1), (1 << (n - 1)) + 1):
        assert counts[shift] == half + 1
    print(f"order {n}: checked {size - 1:,} nonzero XOR masks; "
          f"minimum forced positive-to-negative disagreements {min(counts[1:]):,}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="+")
    for order in parser.parse_args().orders:
        verify(order)
