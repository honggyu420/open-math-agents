"""Generate a residual DIMACS instance, with the one-/three-block table fixed."""
import argparse
import gzip
from itertools import combinations
from math import isqrt
from pathlib import Path
import subprocess
from check_prime_selector_five_runs import blocks
from check_prime_selector_five_table import choose_mask


def small_necklaces(m, limit):
    """FKM order, pruning branches above the requested number of marks."""
    digits = [0]*(m+1)
    def visit(pos, period, mask, weight):
        if pos == m+1:
            if m % period == 0 and not (digits[1] and digits[m]):
                yield mask
            return
        lower = digits[pos-period]
        for bit in range(lower,2):
            if bit and (digits[pos-1] or weight == limit):
                continue
            digits[pos] = bit
            yield from visit(pos+1, period if bit == lower else pos,
                             mask | (bit << (pos-1)), weight+bit)
    yield from visit(1,1,0,0)


def rotate_tuple(D, offset, m):
    return tuple(sorted((x+offset) % m for x in D))


def generate(m, limit, path):
    # owners stores rotations only of the residual shapes. Capping the layer
    # avoids enumerating the ambient 2^m circle or higher-cardinality layers.
    owners = {}
    slots = {}
    variable = 0
    clauses = 0
    with path.open("w+", encoding="ascii") as out:
        out.write(" "*80+"\n")
        def clause(lits):
            nonlocal clauses
            out.write(" ".join(map(str,lits))+" 0\n")
            clauses += 1
        for bits in small_necklaces(m,limit):
            D = tuple(i for i in range(m) if bits >> i & 1)
            if not D or len(blocks(m,D)) < 5:
                continue
            for d in range(m):
                owners[rotate_tuple(D,d,m)] = (D,d)
            pins = []
            for j in D:
                L = tuple(x for x in D if x != j)
                if len(blocks(m,L)) < 5:
                    pins.append((j, (choose_mask(m,L)-j) % m % 2))
            row = {}
            for a in D:
                if all(j == a or (a-j) % m % 2 == s for j,s in pins):
                    variable += 1
                    row[a] = variable
            slots[D] = row
            clause(row.values())
            for v,w in combinations(row.values(),2):
                clause((-v,-w))
        for D,row in slots.items():
            for j in D:
                entry = owners.get(tuple(x for x in D if x != j))
                if entry is None:
                    continue
                lower,delta = entry
                for a,v in row.items():
                    if j == a:
                        continue
                    sign = (a-j) % m % 2
                    for b,w in slots[lower].items():
                        if (b+delta-j) % m % 2 != sign:
                            clause((-v,-w))
        out.seek(0)
        out.write(f"p cnf {variable} {clauses}")
    print(f"m={m}, at most {limit} marks; {len(slots)} residual necklaces, "
          f"{variable} variables, {clauses} clauses", flush=True)
    return slots, owners


def solve(args, slots, owners):
    cmd = [args.z3, "-dimacs"]
    if args.seconds:
        cmd.append(f"-T:{args.seconds}")
    cmd.append(str(args.cnf))
    result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, check=True)
    lines = result.stdout.splitlines()
    print(lines[0],flush=True)
    if lines[0] != "s SATISFIABLE":
        return
    trues = {int(x) for s in lines if s.startswith("v ")
             for x in s[2:].split() if int(x) > 0}
    data = bytearray()
    chosen = {}
    # Store the chosen mark's zero-based index in each ordered FKM necklace.
    for D,row in slots.items():
        choices = [a for a,v in row.items() if v in trues]
        assert len(choices) == 1
        chosen[D] = choices[0]
        data.append(D.index(choices[0]))
    for D,a in chosen.items():
        for j in D:
            if a == j:
                continue
            lower = tuple(x for x in D if x != j)
            if lower in owners:
                representative, offset = owners[lower]
                b = (chosen[representative]+offset) % args.m
            else:
                b = choose_mask(args.m,lower)
            assert b is not None and (a-j) % args.m % 2 == (b-j) % args.m % 2
    print("all returned residual winners passed direct deletion checks", flush=True)
    if args.ranks:
        args.ranks.write_bytes(gzip.compress(bytes(data),mtime=0))
        print(f"{len(data)} winner indices written to {args.ranks}",flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("m", type=int, help="prime circle length")
    p.add_argument("cnf", type=Path)
    p.add_argument("--max-marks", type=int, help="optional partial layer limit")
    p.add_argument("--z3", type=Path, help="optional Z3 executable")
    p.add_argument("--seconds", type=int, default=0)
    p.add_argument("--ranks", type=Path, help="gzip winner indices; partial if capped")
    args = p.parse_args()
    m = args.m
    if m < 7 or any(m % d == 0 for d in range(2,isqrt(m)+1)):
        p.error("choose a prime m >= 7")
    limit = m//2 if args.max_marks is None else min(args.max_marks,m//2)
    if limit < 1:
        p.error("the layer limit must be positive")
    slots, owners = generate(m, limit, args.cnf)
    if args.z3:
        solve(args,slots,owners)
