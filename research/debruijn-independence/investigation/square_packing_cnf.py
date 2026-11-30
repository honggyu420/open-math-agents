"""Generate the exact necklace square-packing threshold problem in DIMACS."""

from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path

from check_necklace_square_packing import necklace_ids


def generate(m, excess, path, enforce_flow=False, nonconstant=False):
    ids, periods = necklace_ids(m)
    size, nvars = 1 << m, len(periods)
    short = [i for i, period in enumerate(periods)
             if period < m and (period > 1 or not nonconstant)]
    target = len(periods) // 2 + excess
    budget = size // 2 - m * target + sum(m - periods[i] for i in short)
    assert budget >= 1
    clauses, charges = [], []
    if nonconstant:
        clauses.extend([(-ids[0] - 1,), (-ids[-1] - 1,)])

    def variable():
        nonlocal nvars
        nvars += 1
        return nvars

    for base in range(0, size, 4):
        corners = [i + 1 for i in ids[base:base + 4]]
        for triple in combinations(corners, 3):
            clauses.append(tuple(-i for i in triple))
        first, second = variable(), variable()
        charges.extend([first, second])
        for triple in combinations(corners, 3):
            clauses.append((first,) + triple)
        clauses.append(tuple([second] + corners))
    square_charges = charges.copy()
    for i in short:
        charges.extend([-i - 1] * (m - periods[i]))

    def totalizer(literals):
        if len(literals) == 1:
            return literals
        mid = len(literals) // 2
        left, right = totalizer(literals[:mid]), totalizer(literals[mid:])
        output = [variable() for _ in range(min(len(literals), budget + 1))]
        for i, lit in enumerate(left):
            clauses.append((-lit, output[i]))
        for j, lit in enumerate(right):
            clauses.append((-lit, output[j]))
        for i, a in enumerate(left, 1):
            for j, b in enumerate(right[:budget + 1 - i], 1):
                clauses.append((-a, -b, output[i + j - 1]))
        return output

    charges_tree = totalizer(charges)
    clauses.append((-charges_tree[-1],))
    if enforce_flow:
        for base in range(0, size, 4):
            corners = [i + 1 for i in ids[base:base + 4]]
            first, second = square_charges[base // 2:base // 2 + 2]
            clauses.append((-second, first))
            clauses.extend((-second, -lit) for lit in corners)
            clauses.extend((-first, -a, -b) for a, b in combinations(corners, 2))
        for t in range(size // 8):
            def digits(i, j):
                return [square_charges[2 * w + k] for w in (i, j) for k in (0, 1)]
            incoming = digits(t, t + size // 8)
            outgoing = digits(2 * t, 2 * t + 1)
            for lhs, rhs in ((incoming, outgoing), (outgoing, incoming)):
                for k in range(1, 5):
                    for a in combinations(lhs, k):
                        for b in combinations(rhs, 5 - k):
                            clauses.append(tuple(-lit for lit in a) + b)
    with path.open('w') as out:
        out.write(f'p cnf {nvars} {len(clauses)}\n')
        for row in clauses:
            out.write(' '.join(map(str, row)) + ' 0\n')
    print(f'm={m} target={target} deficit budget={budget}, {nvars} variables, {len(clauses)} clauses')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('circumference', type=int)
    parser.add_argument('excess', type=int)
    parser.add_argument('output', type=Path)
    parser.add_argument('--flow', action='store_true', help='assert the exact deficit circulation')
    parser.add_argument('--nonconstant', action='store_true', help='exclude the two constant necklaces')
    args = parser.parse_args()
    generate(args.circumference, args.excess, args.output, args.flow, args.nonconstant)
