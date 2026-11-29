"""Search for a binary necklace-bound witness admitting neither straight-chain flip.

Runs the unpinned SAT encoding in the adjoining even_search module.  For each
orientation this adds one clause: at least one condition required for the
flip must fail.  Exit 20 from CaDiCaL proves exhaustive UNSAT at that order.
Optionally ask CaDiCaL for a proof trace for independent replay.
"""
import argparse
from pathlib import Path
import subprocess
import tempfile

from even_search import generate


def forbidden_flip_clause(n, leading_ones):
    total = 1 << n
    rail = [((1 << t) - 1) << (n - t if leading_ones else 0) for t in range(n + 1)]
    on_rail = set(rail)
    conditions = {(word + 1) * (1 if t % 2 == 0 else -1) for t, word in enumerate(rail)}
    for word in rail[1::2]:
        successors = (2 * word % total, (2 * word + 1) % total)
        predecessors = (word // 2, (word + total) // 2)
        for neighbor in successors + predecessors:
            if neighbor not in on_rail:
                conditions.add(-(neighbor + 1))
    return sorted(-lit for lit in conditions)


def run(n, solver, proof):
    if n < 2 or n % 2:
        raise ValueError('order must be positive and even')
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder) / 'base.cnf'
        target = Path(folder) / 'counterexample.cnf'
        generate(n, base)
        with base.open() as original, target.open('w') as out:
            _, _, variables, count = original.readline().split()
            count = int(count) + 2
            print('p cnf', variables, count, file=out)
            for line in original:
                out.write(line)
            for orientation in (False, True):
                print(*forbidden_flip_clause(n, orientation), 0, file=out)
        print(f'n={n}, {variables} variables, {count} clauses', flush=True)
        command = [solver, '-q', '--no-witness', str(target)]
        if proof:
            command.append(str(proof))
        result = subprocess.run(command)
        if result.returncode not in (10, 20):
            raise RuntimeError(f'CaDiCaL returned {result.returncode}')
        return result.returncode == 20


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('order', type=int)
    parser.add_argument('--solver', default='cadical')
    parser.add_argument('--proof', type=Path)
    args = parser.parse_args()
    outcome = run(args.order, args.solver, args.proof)
    print('All saturated simple witnesses admit a straight-chain flip.' if outcome else 'A counterexample exists.')
