"""Generate and replay a resolution proof for every column orbit of the fixed Ramsey gluing."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from encode import encode
from pack_resolution import pack
from replay_packed import replay

LEFT = 59186376
RIGHT = 0xcb94e332f53ae143a3b6933356490b

def image(word, permutation):
    return sum(((word >> (7 - i)) & 1) << (7 - j) for j, i in enumerate(permutation))

def check(solver, folder):
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled.')
    ramsey, symmetry, nv, graph = encode(8, LEFT, RIGHT, 12, 127)
    meta = folder / 'instance.json'
    meta.write_text(json.dumps(graph) + '\n')
    symmetries = graph['autsL']
    assert len(symmetries) == 16 and len(graph['autsG']) == 8
    canonical = {max(image(word, p) for p in symmetries) for word in range(256)}
    assert len(canonical) == 30
    clauses = ramsey + symmetry
    manifest = {**graph, 'nSym': len(symmetry) + 8}
    assert len(ramsey) == 2544 and len(symmetry) == 4318
    body = ''.join(' '.join(map(str, clause)) + ' 0\n' for clause in clauses)
    records = []
    for word in sorted(canonical):
        cnf, trace, packed = (folder / f'column-{word}.{ext}' for ext in ('cnf','lrat','json'))
        units = [(16*i+1)*(1 if word & (128>>i) else -1) for i in range(8)]
        cnf.write_text(f'p cnf {nv} {len(clauses)+8}\n' + body + ''.join(f'{lit} 0\n' for lit in units))
        run = subprocess.run([solver, '--no-elim', '--no-block', '--no-condition', '--lrat', '--no-binary',
                              str(cnf), str(trace)], capture_output=True, text=True)
        if run.returncode != 20:
            raise RuntimeError(f'Solver returned {run.returncode} on column {word}: ' + run.stderr)
        certificate = pack(cnf, trace, manifest, 64)
        packed.write_text(json.dumps(certificate, separators=(',',':')) + '\n')
        steps = replay(cnf, meta, packed)
        assert steps == certificate['steps']
        records.append({'word':word, 'weight':bin(word).count('1'), 'resolution_chains':steps})
        print(f'{word:3}  {steps:6}  verified', flush=True)
    total = sum(row['resolution_chains'] for row in records)
    (folder / 'results.json').write_text(json.dumps(records, indent=2) + '\n')
    print(f'All {len(records)} first-column orbits verified, {total:,} resolution chains.')

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--solver', default='cadical', help='CaDiCaL executable; tested with 2.1.2')
    cli.add_argument('--out', type=Path, help='New directory for the CNF, LRAT and packed proof of each orbit')
    args = cli.parse_args()
    solver = shutil.which(args.solver)
    if solver is None:
        cli.error('Supply a CaDiCaL executable with --solver.')
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        check(solver, args.out)
    else:
        with TemporaryDirectory() as scratch:
            check(solver, Path(scratch))

if __name__ == '__main__':
    main()
