"""Check a packed optimum certificate for an even-order binary de Bruijn graph.

Words are integers in ordinary base two, first symbol most significant.
Bit x, least-significant bit first within each byte, records inclusion of x.
"""
import argparse
import gzip
from math import gcd
from pathlib import Path


def necklace_bound(n):
    length = n + 1
    necklace_count = sum(1 << gcd(length, i) for i in range(length)) // length
    return ((1 << n) * 2 - necklace_count) // 4 + 1


def check(n, data, loops_retained=False):
    if n < 2 or n % 2 or len(data) != (2**n + 7) // 8:
        raise ValueError('wrong order or bitmap length')
    total = 2**n
    def selected(word):
        return (data[word // 8] >> (word % 8)) & 1
    if n == 2 and data[-1] & 240:
        raise ValueError('nonzero padding')
    count = 0
    for word in range(total):
        if selected(word):
            count += 1
            base = 2 * word % total
            for neighbor in (base, base + 1):
                if (loops_retained or neighbor != word) and selected(neighbor):
                    raise ValueError(f'selected neighbors {word} and {neighbor}')
    expected = necklace_bound(n) - int(loops_retained)
    if count != expected:
        raise ValueError(f'{count} does not attain the upper bound {expected}')
    return count


def extract(order, solution, loops_retained=False):
    """Read the solver model and pack the primary word variables."""
    total = 2**order
    certificate = bytearray((total + 7) // 8)
    with solution.open() as stream:
        if stream.readline().strip() != 's SATISFIABLE':
            raise ValueError('expected a satisfiable model')
        for line in stream:
            fields = line.split()
            if not fields or fields[0] != 'v':
                continue
            for lit in map(int, fields[1:]):
                if 1 <= lit <= total:
                    word = lit - 1
                    certificate[word // 8] |= 1 << (word % 8)
    check(order, certificate, loops_retained)
    return certificate


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('order',type=int)
    parser.add_argument('bitmap',type=Path)
    parser.add_argument('--from-model', type=Path)
    parser.add_argument('--loops-retained', action='store_true', help='disallow both constant words and check the corresponding bound')
    args = parser.parse_args()
    if args.from_model:
        data = extract(args.order, args.from_model, args.loops_retained)
        if args.bitmap.suffix == ".gz":
            data = gzip.compress(bytes(data), mtime=0)
        args.bitmap.write_bytes(data)
    data = args.bitmap.read_bytes()
    if args.bitmap.suffix == ".gz":
        data = gzip.decompress(data)
    count = check(args.order, data, args.loops_retained)
    print(f'order {args.order}: {count} vertices, every shift checked, upper bound attained')
