"""Generate an exact SAT instance for the even-order descent-mask construction.

Example: python3 investigation/descent_search.py 16 /tmp/descent.cnf --translation-phases
An ordinary SAT solver can solve the resulting DIMACS file. This reference
encoding uses no score estimates. The verifier is independent of this program.
"""
import argparse
from pathlib import Path


def necklaces(m):
    """Generate each nonadjacent circular mask once, with its primitive period."""
    digits = [0] * (m + 1)

    def visit(pos, period, mask):
        if pos > m:
            if m % period == 0 and not (digits[1] and digits[m]):
                yield mask, period
            return
        lower = digits[pos-period]
        for bit in range(lower, 2):
            if bit and digits[pos-1]:
                continue
            digits[pos] = bit
            new_period = period if bit == lower else pos
            yield from visit(pos+1, new_period, mask | (bit << (pos-1)))

    yield from visit(1, 1, 0)


def generate(n, path, translate):
    if n < 4 or n % 2:
        raise ValueError("expected even word length at least four")
    m = n + 1
    length = m - 2
    window_mask = (1 << length) - 1
    odd_positions = sum(1 << j for j in range(0, length, 2))
    variables = {}
    count = clauses = 0

    def allocate():
        nonlocal count
        count += 1
        return count

    with path.open("w+", encoding="ascii") as output:
        output.write(" " * 70 + "\n")

        def clause(*literals):
            nonlocal clauses
            output.write(" ".join(map(str, literals)) + " 0\n")
            clauses += 1

        def membership(mask):
            if not mask:
                raise ValueError("unexpected empty visible mask")
            offset = (mask & -mask).bit_length()-1 if translate else 0
            shape = mask >> offset
            if shape not in variables:
                v = variables[shape] = allocate()
                # The normalized extremizer selects every nonmonotone word
                # whose descents all start at even one-based positions, and
                # excludes every word whose descents all start at odd positions.
                if shape & odd_positions == 0:
                    clause(v)
                elif shape & odd_positions == shape:
                    clause(-v)
            return -variables[shape] if offset % 2 else variables[shape]

        for mask, period in necklaces(m):
            if mask == 0 or not (mask & (mask-1)):
                continue  # Constants and single marks use the fixed boundary rule.
            cycle = []
            for _ in range(period):
                cycle.append(membership((mask >> 1) & window_mask))
                mask = (mask >> 1) | ((mask & 1) << (m-1))

            # Odd length forces at least one 00 when there is no 11. A running
            # flag rules out a second 00. Thus exactly (period-1)/2 are selected.
            seen_defect = None
            for i, x in enumerate(cycle):
                y = cycle[(i + 1) % period]
                clause(-x, -y)
                flag = allocate()
                clause(x, y, flag)
                if seen_defect is not None:
                    clause(-seen_defect, x, y)
                    clause(-seen_defect, flag)
                seen_defect = flag

        output.seek(0)
        output.write(f"p cnf {count} {clauses}")
    return len(variables), count, clauses


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    parser.add_argument("output", type=Path)
    parser.add_argument("--translation-phases", action="store_true")
    args = parser.parse_args()
    print("membership variables, total variables, clauses:", *generate(args.order, args.output, args.translation_phases))
