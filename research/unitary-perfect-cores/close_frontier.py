"""Replay the larger path searches for cores left by refine_cores.py."""

from ast import literal_eval
from math import lcm
from pathlib import Path

from finite_exponents import completion
from refine_cores import excludes_class

# (residue, period, inclusive lower bound, cutoff, state limit).
# Parameters are witnesses. An unsuccessful search makes no exclusion.
CASES = {
    180625: [(0, 8, 80, 3*10**18, 30_000),
             (4, 8, 72, 3*10**16, 3_000)],
    233523: [(0, 4, 64, 3*10**16, 20_000)],
    600625: [(2, 4, 44, 3*10**12, 3_000)],
    750141: [(0, 4, 72, 3*10**16, 50_000)],
    819025: [(0, 4, 72, 3*10**16, 30_000),
             (2, 4, 72, 3*10**16, 30_000)],
    845883: [(0, 4, 72, 3*10**16, 50_000)],
}


def main():
    frontier = {}
    for line in Path(__file__).with_name("refined_results.txt").read_text().splitlines():
        if "surviving residues mod 60=" in line:
            c = int(line.split()[0])
            residues = literal_eval(line.split("mod 60=")[1])
            if residues:
                frontier[c] = residues
    assert set(CASES) <= frontier.keys()
    unresolved = set(frontier)
    for c, cases in CASES.items():
        upper = max(row[2] for row in cases)
        small = [a for a in range(36, upper) if completion(c, a) is not None]
        assert not small, (c, small)
        retained = []
        for r, m, lower, bound, limit in cases:
            excluded, states = excludes_class(c, r, m, cutoff=bound, lower=lower,
                                             state_limit=limit, accelerated=True)
            print(c, "class", r, "mod", m, "excluded", excluded,
                  "states", states, flush=True)
            if excluded:
                retained.append((r, m))
        period = lcm(60, *(m for _, m in retained))
        if all(any(a % m == r for r, m in retained)
               for a in range(period) if a % 60 in frontier[c]):
            unresolved.remove(c)
    if 75625 in unresolved:
        from certify_75625 import main as check_75625
        check_75625()
        unresolved.remove(75625)
    if 264627 in unresolved:
        from certify_264627 import main as check_264627
        check_264627()
        unresolved.remove(264627)
    print("Further complete exclusions:", len(frontier)-len(unresolved))
    print("Remaining cores:", sorted(unresolved))


if __name__ == "__main__":
    main()
