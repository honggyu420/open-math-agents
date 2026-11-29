"""Audit the maximum over all binary linear sketches at small orders."""

import argparse
from functools import lru_cache
from itertools import combinations


def row_spaces(n, q):
    """Yield one binary reduced row basis for every q-dimensional row space."""
    for pivots in combinations(range(n), q):
        free = [(i, j) for i, pivot in enumerate(pivots)
                for j in range(pivot + 1, n) if j not in pivots]
        for choices in range(1 << len(free)):
            rows = [1 << pivot for pivot in pivots]
            for k, (i, j) in enumerate(free):
                if (choices >> k) & 1:
                    rows[i] |= 1 << j
            yield rows


def quotient_optimum(n, rows, retain_loops=False, forbid_ones=False):
    size = 1 << len(rows)
    adj = [0] * size
    allowed = (1 << size) - 1
    labels = [sum((bin(x & row).count("1") % 2) << j
                  for j, row in enumerate(rows)) for x in range(1 << n)]
    if forbid_ones:
        allowed &= ~(1 << labels[-1])
    for x, a in enumerate(labels):
        for bit in (0, 1):
            y = ((x << 1) | bit) % (1 << n)
            if not retain_loops and x == y:
                continue
            b = labels[y]
            if a == b:
                allowed &= ~(1 << a)
            else:
                adj[a] |= 1 << b
                adj[b] |= 1 << a

    @lru_cache(None)
    def independent(candidates):
        if not candidates:
            return 0
        highest_degree = -1
        pending = candidates
        while pending:
            vertex = pending & -pending
            pending ^= vertex
            j = vertex.bit_length() - 1
            neighbors = adj[j] & candidates
            if neighbors & (neighbors - 1) == 0:
                # An isolated vertex or a leaf belongs to some maximum set.
                return 1 + independent(candidates & ~(vertex | neighbors))
            degree = bin(neighbors).count("1")
            if degree > highest_degree:
                highest_degree, pivot = degree, j
        rest = candidates ^ (1 << pivot)
        return max(independent(rest), 1 + independent(rest & ~adj[pivot]))

    return independent(allowed)


def verify(n):
    if n < 2:
        raise ValueError("order must be at least two")
    for q in range(1, n):
        rows = [1 << j for j in range(q)]
        ordinary = quotient_optimum(q, rows)
        looped = quotient_optimum(q, rows, retain_loops=True)
        best = searched = 0
        for basis in row_spaces(n, q):
            result = quotient_optimum(n, basis)
            assert result <= ordinary
            if q == n - 1 and any(bin(row).count("1") % 2 for row in basis):
                assert result <= looped
            best = max(best, result)
            searched += 1
        if q <= n - 2:
            assert best == looped
        else:
            assert best == quotient_optimum(q, rows, forbid_ones=True)
            if n % 2 == 0:
                assert best == ordinary
        print(f"order {n}, rank {q}: audited {searched:,} kernels; "
              f"best lifted size {best << (n - q):,}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="+", type=int)
    for order in parser.parse_args().orders:
        verify(order)
