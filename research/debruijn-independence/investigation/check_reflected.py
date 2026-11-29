"""Check reverse-complement symmetry and full optimality, or emit the half-size search."""
import argparse
import gzip
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from even_certificates import check
from even_search import cycles


def reverse_complement(word, n):
    return ((1 << n) - 1) ^ int(f"{word:0{n}b}"[::-1], 2)


def emit_half(n, output):
    """Variables represent reflection orbits. Only the lower necklace families are needed."""
    variables = {}
    clauses = []
    count = 0

    def fresh():
        nonlocal count
        count += 1
        return count

    def word_var(word):
        key = min(word, reverse_complement(word, n))
        if key not in variables:
            variables[key] = fresh()
        return variables[key]

    clauses.append((word_var(0),))
    for parity in (0, 1):
        for circle in cycles(n, parity):
            weight = bin(circle[0]).count("1")
            completed = weight + ((weight % 2) ^ parity)
            if len(circle) == 1 or completed > n // 2:
                continue
            previous = None
            for x, y in zip(circle, circle[1:] + circle[:1]):
                a, b = word_var(x), word_var(y)
                clauses.append((-a, -b))
                # Once an unselected-unselected edge is seen, forbid any later one.
                flag = fresh()
                clauses.append((a, b, flag))
                if previous is not None:
                    clauses.extend([(-previous, a, b), (-previous, flag)])
                previous = flag
    with output.open("w") as stream:
        print("p cnf", count, len(clauses), file=stream)
        for clause in clauses:
            print(*clause, 0, file=stream)
    return variables


def verify(n, data):
    count = check(n, data)
    for word in range(1 << n):
        other = reverse_complement(word, n)
        if ((data[word // 8] >> (word % 8)) ^ (data[other // 8] >> (other % 8))) & 1:
            raise ValueError(f"reflection mismatch at {word}")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--bitmap", type=Path)
    mode.add_argument("--cnf", type=Path)
    args = parser.parse_args()
    if args.n < 2 or args.n % 2:
        parser.error("n must be positive and even")
    if args.cnf:
        emit_half(args.n, args.cnf)
    else:
        data = args.bitmap.read_bytes()
        if args.bitmap.suffix == ".gz":
            data = gzip.decompress(data)
        print(f"n={args.n}, {verify(args.n, data)} selected, all shifts and reflections checked")
