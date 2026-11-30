"""Check the labeled necklace matrix identities and the complement distance bound."""

from argparse import ArgumentParser
from math import gcd

from check_necklace_holes import all_matchings, partitions, solve


def odd_run_label(w, n):
    word = format(w, f"0{n}b")
    return (n - len(word.lstrip("1"))) % 2 and (n - len(word.rstrip("0"))) % 2


def odd_run_component_rows(n):
    parts, _ = partitions(n)
    filtered = [[[w for w in row if odd_run_label(w, n)]
                 for row in side if len(row) > 1] for side in parts]
    ids = [{w: i for i, row in enumerate(side) for w in row}
           for side in filtered]
    return parts, filtered, ids


def orthogonal(rows, ids):
    column_masks = [0] * len(rows[1])
    for col, labels in enumerate(rows[1]):
        for w in labels:
            column_masks[col] ^= 1 << ids[0][w]
    for i, labels in enumerate(rows[0]):
        prod = 0
        for w in labels:
            prod ^= column_masks[ids[1][w]]
        assert prod == 1 << i
    assert len(rows[0]) == len(rows[1])


def exact_fixed(n, parts, rows, ids):
    reflect = [(1 << n) - 1 - int(format(w, f"0{n}b")[::-1], 2)
               for w in range(1 << n)]
    total = fixed = compatible_fixed = 0
    for matching in all_matchings(rows, ids):
        total += 1
        if all(reflect[w] in matching for w in matching):
            fixed += 1
            compatible_fixed += solve(n, parts, matching, simple=True)[0] is not None
    assert total % 2 == fixed % 2 == 1
    return total, fixed, compatible_fixed


def distance(n, simple):
    def necklaces(k):
        return sum(1 << gcd(k, j) for j in range(k)) // k

    M = 1 << (n - 1)
    target = M - necklaces(n + 1) // 4 + simple
    con = sum(1 << gcd(n, j) for j in range(n)
              if (n // gcd(n, j)) % 2 == 1) // (2*n)
    singles = target - (M - necklaces(n - 1) + 2 * simple)
    doubles = max(2 * (target - M + con), M - n * (M - target))
    s = max(0, min(singles, doubles, M // 2))
    lo, hi = 0, s
    while lo < hi:
        candidate = (lo + hi) // 2
        if candidate * M * (n - 1) >= (s - candidate) * (M - s + candidate):
            hi = candidate
        else:
            lo = candidate + 1
    return 4 * lo


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="+", type=int)
    parser.add_argument("--enumerate", action="store_true",
                        help="also enumerate matchings up to order 10")
    args = parser.parse_args()
    for n in args.orders:
        assert n >= 4 and n % 2 == 0
        if n <= 14:
            rows, ids = partitions(n)
            orthogonal(rows, ids)
            parts, rows, ids = odd_run_component_rows(n)
            orthogonal(rows, ids)
            if args.enumerate and n <= 10:
                counts = exact_fixed(n, parts, rows, ids)
                print(f"order {n}: odd-run matchings, fixed, fixed compatible = {counts}")
        print(f"order {n}: complement distance lower bounds "
              f"{distance(n, False)} looped, {distance(n, True)} simple")
