"""Find full complemented orbits whose external neighbors straddle the Fourier cut."""
import argparse
from collections import defaultdict
from functools import lru_cache

from low_amplitude import coefficient_grid, signed_sums


def count(n, precision, check_graph=False):
    if n < 8 or n % 2:
        raise ValueError('choose an even order of at least eight')
    scale = 1 << precision
    if scale <= 6 * n:
        raise ValueError('choose a higher precision')
    coefficients = coefficient_grid(n, scale)
    half = n // 2
    mask = (1 << half) - 1
    high = 1 << (n - 1)
    context_mask = high - 1
    left, right = (signed_sums(s) for s in
                   (coefficients[:half], coefficients[half:]))

    def rotate(word):
        return (word >> 1) | ((1 - (word & 1)) * high)

    def orbit(first):
        words = []
        word = first
        for _ in range(2 * n):
            words.append(word)
            word = rotate(word)
        return words

    def score(word):
        return left[word & mask][1] + right[word >> half][1]

    def radius_squared(word):
        x, y = left[word & mask]
        a, b = right[word >> half]
        return (x+a)**2 + (y+b)**2

    cells = defaultdict(list)
    for word, (x, y) in enumerate(right):
        cells[x // scale, y // scale].append((x, y, word))
    inner = 2 * scale - 3 * n
    # Round 2*scale/(1 - 12/n²) up, then include coordinate uncertainty.
    denom = n*n - 12
    outer = (2 * scale * n*n + denom - 1) // denom + 3*n
    inside = 0
    shell_representatives = set()
    for lower_bits, (a, b) in enumerate(left):
        for i in range((-a-outer)//scale, (-a+outer)//scale+1):
            for j in range((-b-outer)//scale, (-b+outer)//scale+1):
                for x, y, upper_bits in cells.get((i, j), ()):
                    r2 = (a+x)**2 + (b+y)**2
                    if r2 < inner**2:
                        inside += 1
                    elif r2 <= outer**2:
                        word = (upper_bits << half) | lower_bits
                        shell_representatives.add(min(orbit(word)))

    exact_scale = 8 * n * (2*n*n)**n
    exact_coefficients = coefficient_grid(n, exact_scale)

    @lru_cache(None)
    def tie_is_free(context):
        # Each normalized coordinate is an algebraic integer of degree < n,
        # and each conjugate is bounded by 2n². Its norm separates zero.
        signs = [2*((context >> (j-1)) & 1)-1 for j in range(1, n)]
        tail = exact_coefficients[1:]
        imaginary = sum(v * c[1] for v, c in zip(signs, tail))
        if abs(imaginary) > 2*n:
            return False
        real = sum(v * c[0] for v, c in zip(signs, tail))
        first = exact_coefficients[0][0]
        # A context on a zero-amplitude cycle cannot be colored freely.
        return min(abs(real-first), abs(real+first)) > 2*n

    def required_tie_colors(words):
        scores = [score(word) for word in words]
        required = {}
        for k, word in enumerate(words):
            a = 2*(word & 1)-1
            other = word ^ 1
            predecessor = other & context_mask
            successor = rotate(other) >> 1
            tests = [
                (2*scale - a*scores[k-1], predecessor, -a),
                (2*scale + a*scores[(k+1) % (2*n)], successor, a),
            ]
            for margin, context, requested in tests:
                if margin > 2*n:
                    continue
                if margin < -2*n or not tie_is_free(context):
                    return None
                if context in required and required[context] != requested:
                    return None
                required[context] = requested
        return required

    candidates = []
    for first in shell_representatives:
        words = orbit(first)
        required = required_tie_colors(words)
        if required is not None:
            new_words = sum(radius_squared(word) >= inner**2 for word in words)
            candidates.append((len(required), first, new_words, required))

    fixed = {}
    shell = 0
    with_ties = 0
    chosen = []
    for num_ties, first, new_words, required in sorted(candidates):
        if all(c not in fixed or fixed[c] == v for c, v in required.items()):
            chosen.append(first)
            fixed.update(required)
            shell += new_words
            with_ties += bool(num_ties)

    if check_graph:
        explicitly_low = {word for first in chosen for word in orbit(first)}
        colors = bytearray(high)
        for context in range(high):
            default = 1 if score(context << 1) > 2*n else -1
            colors[context] = fixed.get(context, default) > 0
        parity = {}
        for word in range(1 << n):
            if word in explicitly_low or radius_squared(word) < inner**2:
                assert word >> 1 not in parity
                parity[word >> 1] = bin(word).count('1') % 2
        assert len(parity) == inside + shell
        expected = ((n-1)*(1 << n) + inside + shell) // (2*n)
        for offset in (0, 1):
            for context, value in parity.items():
                colors[context] = value ^ offset
            selected = bytearray(colors[w & context_mask] == 0 and colors[w >> 1] == 1
                                 for w in range(1 << n))
            assert sum(selected) == expected
            for word, member in enumerate(selected):
                if member:
                    assert not selected[word >> 1]
                    assert not selected[(word >> 1) | high]
    return inside, shell, with_ties


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='+')
    parser.add_argument('--precision', default=36, type=int)
    parser.add_argument('--check-graph', action='store_true')
    args = parser.parse_args()
    for n in args.orders:
        inside, shell, with_ties = count(n, args.precision, args.check_graph)
        lower_bound = ((n-1)*(1 << n) + inside + shell + 2*n-1) // (2*n)
        print(f'n={n} disk={inside} extra_eligible={shell} '
              f'chosen_tie_orbits={with_ties} lower_bound={lower_bound}', flush=True)
