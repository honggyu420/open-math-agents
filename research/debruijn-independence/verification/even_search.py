"""Test saturation of the binary even-order necklace bound with both constant words selected."""
import sys
from pathlib import Path

def cycles(n, parity=0):
    limit = 1 << n
    seen = set()
    for start in range(limit):
        if start in seen:
            continue
        orbit = []
        v = start
        while v not in seen:
            orbit.append(v)
            seen.add(v)
            v = (2*v) % limit + ((bin(v).count('1') % 2) ^ parity)
        assert v == start and len(orbit) % 2 == 1
        yield orbit

def generate(n, fname):
    limit = 1 << n
    clauses = []
    counter = limit
    def fresh():
        nonlocal counter
        counter += 1
        return counter
    for v in range(limit):
        for w in (2*v % limit, 2*v % limit + 1):
            if w != v:
                clauses.append((-(1+v), -(1+w)))
    clauses.extend([(1,), (limit,)])
    # Each parity extension has exactly one constant singleton. In a
    # maximum set that singleton must be selected, and each other odd
    # orbit must have exactly one consecutive pair of unselected words.
    for parity in (0, 1):
        for orbit in cycles(n,parity):
            if len(orbit) == 1:
                continue
            previous = None
            for a,b in zip(orbit, orbit[1:]+orbit[:1]):
                flag = fresh()
                if previous is not None:
                    clauses.extend([(-previous, 1+a, 1+b),(-previous,flag)])
                clauses.append((1+a,1+b,flag))
                previous = flag
    with open(fname,'w') as f:
        print('p cnf',counter,len(clauses),file=f)
        for row in clauses:
            print(*row,0,file=f)
if __name__=='__main__':
    generate(int(sys.argv[1]),sys.argv[2])
