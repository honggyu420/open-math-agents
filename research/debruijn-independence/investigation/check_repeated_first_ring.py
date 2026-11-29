"""Test simultaneous sharp extensions on primitive neighbors of repeated fibers."""
import argparse
import struct
import subprocess
import tempfile
from check_repeated_fibers import build, rotation_minimum


class Clauses:
    def __init__(self):
        self.variables = {}
        self.graph = []
        self.reverse = []

    def literal(self, word, value):
        if word not in self.variables:
            self.variables[word] = len(self.graph)
            self.graph.extend(([], []))
            self.reverse.extend(([], []))
        return self.variables[word] + value

    def imply(self, lhs, rhs):
        for a, b in ((lhs, rhs), (rhs^1, lhs^1)):
            self.graph[a].append(b)
            self.reverse[b].append(a)

    def solve(self):
        seen = bytearray(len(self.graph))
        order = []
        for root in range(len(seen)):
            if seen[root]:
                continue
            stack = [(root, 0)]
            seen[root] = 1
            while stack:
                v, i = stack[-1]
                if i == len(self.graph[v]):
                    order.append(v)
                    stack.pop()
                else:
                    w = self.graph[v][i]
                    stack[-1] = v, i+1
                    if not seen[w]:
                        seen[w] = 1
                        stack.append((w, 0))
        component = [-1] * len(seen)
        for seed in reversed(order):
            if component[seed] >= 0:
                continue
            stack = [seed]
            component[seed] = seed
            while stack:
                for v in self.reverse[stack.pop()]:
                    if component[v] == -1:
                        component[v] = seed
                        stack.append(v)
        for word, label in self.variables.items():
            if component[label] == component[label+1]:
                return None, word
        top = {v:i for i, v in enumerate(reversed(order))}
        return {w:int(top[component[v+1]] > top[component[v]]) for w,v in self.variables.items()}, None


def windows(word, m):
    result = []
    for _ in range(m):
        result.append(word >> 1)
        word = ((word << 1) & ((1 << m)-1)) | (word >> (m-1))
    return result


def check(m, native=None, proof=None, only=None, variants=None, selected=None, ordered=False, prefer=None):
    decisions, repeated, _, _, _ = build(m, only, variants)
    if native:
        # Fixed little-endian interchange of 64-bit integers. The native solver
        # independently reconstructs all necklace and shift clauses.
        with tempfile.TemporaryFile() as stream:
            stream.write(struct.pack('<3Q', m, len(decisions), len(repeated)))
            for w, b in sorted(decisions.items()):
                stream.write(struct.pack('<Q', 2*w+b))
            for w in sorted(repeated):
                stream.write(struct.pack('<Q', w))
            stream.seek(0)
            export = ['--write-selected', selected] if selected else []
            if prefer:
                export.extend(['--prefer-descent', prefer])
            if ordered:
                export.append('--ordered')
            subprocess.run([native, *([proof] if proof else []), *export], stdin=stream, check=True)
        return
    touched = {rotation_minimum(2*x+b, m)[0] for x in decisions for b in (0, 1)} - repeated
    constraints = Clauses()
    for x, b in decisions.items():
        literal = constraints.literal(x, b)
        constraints.imply(literal^1, literal)
    for orbit in touched:
        sequence = windows(orbit, m)
        i = next(i for i, x in enumerate(sequence) if x in decisions)
        anchor = decisions[sequence[i]]
        sequence = sequence[i:] + sequence[:i]
        # y_j=x_j XOR (j mod 2). The unique equality of consecutive x's
        # is the unique jump from y_0=anchor to y_m=1-anchor. Forbid hops
        # in the opposite direction. The 11 exclusions are added below.
        for j in range(m):
            current = constraints.literal(sequence[j], 1 ^ anchor ^ (j%2))
            successor = constraints.literal(sequence[(j+1)%m], 1 ^ anchor ^ ((j+1)%2))
            constraints.imply(current, successor)
    for x, v in constraints.variables.items():
        head = (x << 1) % (1 << (m-1))
        for y in (head, head+1):
            if x != y and y in constraints.variables:
                constraints.imply(v+1, constraints.variables[y])
    result, conflict = constraints.solve()
    if result is None:
        print(f'm={m}, {len(touched)} primitive neighbors, {len(constraints.variables)} distinct words, '
              f'no simultaneous sharp extension, contradictory word {conflict:0{m-1}b}')
        return False
    assert all(result[x] == b for x,b in decisions.items())
    assert all(sum(result[x] for x in windows(o,m)) == (m-1)//2 for o in touched)
    for x, b in result.items():
        if b:
            head = (x << 1) % (1 << (m-1))
            assert all(x == y or not result.get(y) for y in (head, head+1))
    print(f'm={m}, {len(touched)} primitive neighbors, {len(result)} distinct words, '
          f'simultaneous sharp extension, {sum(result.values())} selected')
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m', type=int, nargs='+')
    parser.add_argument('--native', help='path to compiled first_ring_2sat.cpp for large cases')
    parser.add_argument('--write-conflict', help='write two implication paths for an unsatisfiable native run')
    parser.add_argument('--prefer-descent', help='prefer a raw order-32 descent seed and report forced changes')
    parser.add_argument('--ordered', action='store_true', help='impose the compulsory ascending ordered-word choices')
    parser.add_argument('--write-selected', help='export a native solution as sorted little-endian uint32 words')
    parser.add_argument('--only-center', action='append', help='use only the named primitive mask block, repeatable')
    parser.add_argument('--variant', action='append', default=[], metavar='MASK:START:FLIP:RIGHT',
                        help='choose distinguished mark index, color inversion and correction endpoint')
    args = parser.parse_args()
    variants = {}
    for item in args.variant:
        name, start, flip, right = item.split(':')
        variants[name] = int(start), int(flip), int(right)
    if args.write_conflict and (not args.native or len(args.m) != 1):
        parser.error('--write-conflict requires one m and --native')
    if args.write_selected and (not args.native or len(args.m) != 1):
        parser.error('--write-selected requires one m and --native')
    if args.ordered and not args.native:
        parser.error('--ordered requires the native solver')
    if args.prefer_descent and (not args.native or args.m != [33]):
        parser.error('--prefer-descent requires one native order-32 run, m=33')
    for m in args.m:
        check(m, args.native, args.write_conflict, args.only_center, variants, args.write_selected, args.ordered, args.prefer_descent)
