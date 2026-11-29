"""Replay a text LRAT proof, trim to the empty clause, and pack Cole Dexter's resolution checker tokens."""
import argparse
import json
from collections import Counter
from pathlib import Path

def read_dimacs(path):
    clauses = {}
    declared = None
    pending = []
    with path.open() as stream:
        for line in stream:
            fields = line.split()
            if not fields or fields[0] == 'c':
                continue
            if fields[0] == 'p':
                assert fields[1] == 'cnf'
                declared = int(fields[3])
                continue
            for lit in map(int, fields):
                if lit:
                    pending.append(lit)
                else:
                    clauses[len(clauses)+1] = frozenset(pending)
                    pending.clear()
    assert not pending and declared == len(clauses)
    return clauses

def resolve(a, b, pivot):
    assert -pivot in a and pivot in b
    assert {x for x in a if -x in b} == {-pivot}
    return (a | b) - {-pivot, pivot}

def rup(target, hints, clauses):
    # A retained clause may be stronger than its LRAT destination. Replaying
    # with these subclauses yields the same units or an earlier contradiction.
    falsified = set(target)
    trail = []
    for hint in hints:
        if hint <= 0:
            raise ValueError('RAT hints are unsupported. Regenerate a RUP-only LRAT proof.')
        reasons = clauses[hint]
        if any(-x in falsified for x in reasons):
            continue
        remaining = reasons - falsified
        if not remaining:
            acc = reasons
            chain = [hint]
            break
        if len(remaining) != 1:
            raise ValueError(f'nonunit LRAT hint {hint}, remaining {len(remaining)}')
        pivot = next(iter(remaining))
        trail.append((pivot,hint))
        falsified.add(-pivot)
    else:
        raise ValueError('RUP chain has no conflict')
    for pivot,hint in reversed(trail):
        if -pivot in acc:
            acc = resolve(acc,clauses[hint],pivot)
            chain.append(hint)
    assert acc <= target
    return acc,tuple(chain)

def read_lrat(path, clauses):
    proofs = {}
    for old,c in clauses.items():
        if not c: return old,proofs
    with path.open() as stream:
        for line in stream:
            fields = line.split()
            if not fields or fields[0] in ('c','s'):
                continue
            idx = int(fields[0])
            if fields[1] == 'd':
                for old in fields[2:-1]:
                    clauses.pop(int(old), None)
                continue
            sep = fields.index('0',1)
            assert fields[-1] == '0'
            goal = frozenset(map(int,fields[1:sep]))
            if any(-x in goal for x in goal):
                raise ValueError(f'tautological LRAT target {idx}')
            try:
                obtained,reason = rup(goal,map(int,fields[sep+1:-1]),clauses)
            except (ValueError,KeyError,AssertionError) as e:
                raise ValueError(f'addition {idx}: {e}') from e
            proofs[idx] = reason
            clauses[idx] = obtained
            if not obtained:
                return idx,proofs
    raise ValueError('no empty clause was derived')

def pack(path, lrat, manifest, chunk_size):
    clauses = read_dimacs(path)
    first_count = len(clauses)
    nram, nsym = manifest['nRamsey'],manifest['nSym']
    assert nram+nsym == first_count
    empty,proofs = read_lrat(lrat,clauses)
    if empty <= first_count:
        raise ValueError('empty initial clause needs a separate Lean triviality proof')
    keep = set()
    stack = [empty]
    while stack:
        idx = stack.pop()
        if idx in keep:
            continue
        keep.add(idx)
        stack.extend(proofs.get(idx,()))
    base = sorted(i for i in keep if i<=first_count)
    derived = sorted(i for i in keep if i>first_count)
    slots = {idx:j for j,idx in enumerate(base)}
    free = []
    peak = len(base)
    uses = Counter(i for row in derived for i in set(proofs[row]))
    toks = []
    max_chain = 0
    for idx in derived:
        chain = proofs[idx]
        indices = [slots[i] for i in chain]
        for i in set(chain):
            uses[i] -= 1
            if not uses[i]:
                free.append(slots.pop(i))
        if free:
            dest = free.pop()
        else:
            dest = peak
            peak += 1
        slots[idx] = dest
        toks.extend([dest+1, *(sl+1 for sl in indices), 0])
        max_chain = max(max_chain,len(chain))
    depth = max(1,(peak-1).bit_length())
    bits = max(1,peak.bit_length())
    chunks = [hex(sum(v << (bits*j) for j,v in enumerate(toks[i:i+chunk_size])))
              for i in range(0,len(toks),chunk_size)]
    return {'depth':depth,'tokBits':bits,'perChunk':chunk_size,'steps':len(derived),
            'chainFuel':max_chain,'rMask':hex(sum(1<<(i-1) for i in base if i<=nram)),
            'sMask':hex(sum(1<<(i-1-nram) for i in base if i>nram)),
            'chunks':chunks,'originalKept':len(base),'maxSlots':peak,'tokens':len(toks)}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('cnf',type=Path)
    parser.add_argument('lrat',type=Path)
    parser.add_argument('manifest',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--chunk-size',type=int,default=64)
    args=parser.parse_args()
    packed=pack(args.cnf,args.lrat,json.loads(args.manifest.read_text()),args.chunk_size)
    args.output.write_text(json.dumps(packed,separators=(',',':'))+'\n')
    print({k:v for k,v in packed.items() if k not in ('rMask','sMask','chunks')})
