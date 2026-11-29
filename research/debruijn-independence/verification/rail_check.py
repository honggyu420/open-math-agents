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


def forbidden_mixed_clause(n, orientation):
    """The straight chain with the same mixed pair is always excluded."""
    bad = []
    h = n // 2
    for j in range(h):
        for u in range(1 << (h - 1)):
            half = format(u, '0{}b'.format(h - 1)) if h > 1 else ''
            word = ''.join(a * 2 for a in half[:j]) + orientation + ''.join(a * 2 for a in half[j:])
            shifted_paired = all(word[k] == word[k + 1] for k in range(1, n - 1, 2))
            if not shifted_paired:
                bad.append(-(int(word, 2) + 1))
    return bad


def run(n, solver, proof, mixed=False):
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
                clause = (forbidden_mixed_clause(n, '10' if orientation else '01') if mixed
                          else forbidden_flip_clause(n, orientation))
                print(*clause, 0, file=out)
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
    parser.add_argument('--single-mixed', action='store_true', help='test uniform selection of every nonexceptional word with one mixed pair of one orientation')
    args = parser.parse_args()
    outcome = run(args.order, args.solver, args.proof, args.single_mixed)
    print('All saturated simple witnesses satisfy the tested property.' if outcome else 'A counterexample exists.')
