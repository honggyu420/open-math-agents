"""Construct compatible necklace matchings by descending weight and testing one-runs."""
from argparse import ArgumentParser
from collections import defaultdict
from functools import lru_cache

from check_necklace_holes import affine, all_matchings, partitions


def popcount(x):
    return bin(x).count("1")


class RunRecursion:
    def __init__(self, n, simple=False):
        self.n = n
        self.simple = simple
        self.m = m = n + 1
        full = (1 << m) - 1

        @lru_cache(None)
        def canonical(s):
            return min((s >> j) | ((s & ((1 << j) - 1)) << (m-j)) for j in range(m))

        def label(s, i):
            return sum(((s >> ((i+j) % m)) & 1) << (n-j) for j in range(1, m))

        self.omitted = {0, full, canonical(3), canonical(full ^ 3)} if simple else set()
        self.bias_words = {0, 1, (1 << n)-2, (1 << n)-1} if simple else set()
        self.bias = sum(1 << w for w in self.bias_words)
        self.path = sum(1 << ((1 << j)-1) for j in range(1, n)) if simple else 0
        self.top_label = (1 << n) - 1
        self.top_child = canonical(full-1)
        self.layers = defaultdict(list)
        self.constraints = []
        for s in range(1, full):
            if s != canonical(s):
                continue
            run_rules = []
            for start in range(m):
                if ((s >> start) & 1) == 0 or (s >> ((start-1) % m)) & 1:
                    continue
                i = start
                higher_labels = 0
                options = {}
                while (s >> i) & 1:
                    current = label(s, i)
                    options[current] = canonical(s ^ (1 << i))
                    add = full ^ s
                    while add:
                        higher_labels ^= 1 << label(s | add, i)
                        add = (add-1) & (full ^ s)
                    i = (i+1) % m
                direct = 0
                # A periodic necklace may give a label once in each translated run.
                for w in options:
                    direct ^= 1 << w
                self.constraints.append(higher_labels ^ direct)
                run_rules.append((higher_labels, popcount((higher_labels ^ direct) & self.bias) % 2, options))
            self.layers[popcount(s)].append((s, run_rules))
        self.nodes = 0

    def satisfies(self, matching):
        bits = sum(1 << w for w in matching)
        return (popcount(bits & self.path) % 2 == 0 and
                all(popcount((bits ^ self.bias) & row) % 2 == 0 for row in self.constraints))

    def generate(self):
        """Enumerate choices in each constrained bipartite layer, with backtracking."""
        def layer(k, bits, upward):
            self.nodes += 1
            if not k:
                if (0 in upward) != self.simple and popcount(bits & self.path) % 2 == 0:
                    yield bits
                return
            pending = []
            for s, rules in self.layers[k]:
                active = [choices for h, bias, choices in rules if (popcount(bits & h) % 2) ^ bias]
                if s in upward or s in self.omitted:
                    if active:
                        return
                else:
                    if not active:
                        return
                    # Translated copies have exactly the same labels; disjoint
                    # stabilizer orbits have disjoint labels.
                    common = set(active[0]).intersection(*(set(row) for row in active[1:]))
                    if not common:
                        return
                    pending.append([(w,active[0][w]) for w in sorted(common)])
            pending.sort(key=len)

            def descend(i, chosen, used):
                if i == len(pending):
                    yield from layer(k-1, bits | chosen, used)
                    return
                for w, target in pending[i]:
                    if target not in used and target not in self.omitted:
                        yield from descend(i+1, chosen | (1 << w), used | {target})

            yield from descend(0, 0, set())
        yield from layer(self.m-1, 0 if self.simple else 1 << self.top_label,
                         set() if self.simple else {self.top_child})

    def reference_matchings(self):
        rows, _ = partitions(self.n)
        if self.simple:
            for parity, side in enumerate(rows):
                def keep(row):
                    w = row[0]
                    omitted = (popcount(w) % 2) ^ parity
                    v = (w << 1) | omitted
                    can = min((v >> j) | ((v & ((1 << j)-1)) << (self.m-j)) for j in range(self.m))
                    return can not in self.omitted
                rows[parity] = [row for row in side if keep(row)]
        ids = [{w: i for i, row in enumerate(side) for w in row} for side in rows]
        rows[0] = [[w for w in row if w in ids[1]] for row in rows[0]]
        return all_matchings(rows, ids)

    def reference_valid(self, holes):
        flips = holes ^ self.bias_words
        if not affine(self.n, flips):
            return False
        if not self.simple:
            return True
        # Integrate 1+F+b along the path from the zero to the one context.
        return sum(((1 << j)-1) not in flips for j in range(1, self.n)) % 2 == 0


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="+", type=int)
    parser.add_argument("--simple", action="store_true")
    parser.add_argument("--first", action="store_true")
    args = parser.parse_args()
    for n in args.orders:
        assert n % 2 == 0 and n >= (4 if args.simple else 2)
        test = RunRecursion(n, args.simple)
        if args.first:
            bits = next(test.generate())
            holes = {w for w in range(1 << n) if (bits >> w) & 1}
            assert test.reference_valid(holes) and test.satisfies(holes)
            print(f"order {n}: first feasible matching in {test.nodes} layer nodes", flush=True)
        else:
            expected = set()
            total = 0
            for holes in test.reference_matchings():
                total += 1
                valid = test.reference_valid(holes)
                assert valid == test.satisfies(holes)
                if valid:
                    expected.add(sum(1 << w for w in holes))
            constructed = list(test.generate())
            assert len(constructed) == len(expected) and set(constructed) == expected
            print(f"order {n}: {len(expected)} compatible among {total} matchings; "
                  f"descending construction has {test.nodes} layer nodes", flush=True)
