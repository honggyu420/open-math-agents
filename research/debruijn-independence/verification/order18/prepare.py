"""Generate the finite Lean certificates from the supplied bitset and parity orbits."""
from pathlib import Path
import argparse
import hashlib
import os
import re
import shutil

def generate(n, mask, page_bits=9, block_depth=11):
    cap=bin(mask).count('1')
    page_size=2**page_bits
    quantity=2**(n-page_bits)
    pages = [((mask >> (k*page_size)) % (1<<page_size)) for k in range(quantity)]
    # Select from a small balanced tree. Each leaf fits in a few machine words.
    def tree(lo,hi):
        if hi==lo+1:
            return hex(pages[lo])
        mid=(lo+hi)//2
        return f'(if k < {mid} then {tree(lo,mid)} else {tree(mid,hi)})'
    txt=['import Cert','set_option maxRecDepth 100000','set_option maxHeartbeats 0','namespace OMA.DeBruijnCert']
    groups=[tree(lo,lo+32) for lo in range(0,quantity,32)]
    for j,expr in enumerate(groups):
        txt.append(f'private def page{n}_{j} (k : ℕ) : ℕ := {expr}')
    def outer(lo,hi):
        if hi==lo+1:
            return f'page{n}_{lo} k'
        mid=(lo+hi)//2
        return f'(if k < {mid*32} then {outer(lo,mid)} else {outer(mid,hi)})'
    txt.append(f'private def page{n} (k : ℕ) : ℕ := {outer(0,len(groups))}')
    txt.append(f'private def selected{n} (i : ℕ) : Bool := (page{n} (i/{page_size})).testBit (i%{page_size})')
    fname = f'(checked {n} selected{n})'
    for d in range(block_depth,n+1):
        for i in range(0,2**n,2**d):
            count=bin((mask >> i) % (1<<2**d)).count('1')
            prefix=f'private theorem cnt{n}_{d}_{i} : tally {fname} {d} {i} = {count} := by'
            if d==block_depth:
                txt.append(prefix+' rfl')
            else:
                j=i+2**(d-1)
                txt.extend([prefix,f'  change tally {fname} {d-1} {i} + tally {fname} {d-1} {j} = {count}',
                            f'  rw [cnt{n}_{d-1}_{i}, cnt{n}_{d-1}_{j}]'])
    txt.extend([f'theorem lower{n} : {cap} ≤ OMA.S_oeis_a006946.indepNum {n} := by',
                f'  rw [← cnt{n}_{n}_0]',f'  exact certificate {n} selected{n}',f'#print axioms lower{n}','end OMA.DeBruijnCert'])
    Path(f'Instance{n}.lean').write_text('\n\n'.join(txt)+'\n')


def split(n):
    folder=Path('slim')
    original=Path(f'Instance{n}.lean').read_text()
    data, proofs=original.split(f'private theorem cnt{n}_',1)
    proofs=f'private theorem cnt{n}_'+proofs
    # Export the table and the small kernel proof terms across batch boundaries.
    data=data.replace('import Cert','module\npublic import Cert\n@[expose] public section').replace('private def','def')
    data_name=f'WitnessData{n}'
    (folder/(data_name+'.lean')).write_text(data+'\nend OMA.DeBruijnCert\n')
    proof_blocks=re.split(f'(?=private theorem cnt{n}_)',proofs)
    elementary=[s for s in proof_blocks if s and ':= by rfl' in s]
    higher=[s for s in proof_blocks if s and ':= by rfl' not in s]
    names=[]
    for b,chunk in enumerate(elementary):
        name=f'Witness{n}Block{b}'
        names.append(name)
        (folder/(name+'.lean')).write_text(f'module\npublic import {data_name}\npublic section\nset_option maxRecDepth 100000\nset_option maxHeartbeats 0\nnamespace OMA.DeBruijnCert\n'+chunk.replace('private theorem', 'theorem')+'\nend OMA.DeBruijnCert\n')
    (folder/(f'LowerSplit{n}.lean')).write_text('module\n'+'\n'.join('public import '+x for x in names)+'\npublic section\nset_option maxRecDepth 100000\nset_option maxHeartbeats 0\nnamespace OMA.DeBruijnCert\n'+''.join(higher).replace('private theorem','theorem'))
    print(len(names),'leaf modules')


def cycles(n):
    limit = 2**n
    seen = set()
    for start in range(limit):
        if start in seen:
            continue
        orbit = []
        i = start
        while i not in seen:
            seen.add(i)
            orbit.append(i)
            i = 2*i % limit + bin(i).count("1") % 2
        assert i == start and len(orbit)%2
        yield orbit


def mask_expression(mask, limbs, width=512):
    if not mask:
        return '0'
    if limbs == 1:
        return hex(mask)
    half=limbs//2
    low=mask % (1 << (half*width))
    high=mask >> (half*width)
    if not high:
        return mask_expression(low,half,width)
    high_expr=f'({mask_expression(high,half,width)} <<< {half*width})'
    return f'({mask_expression(low,half,width)} ||| {high_expr})' if low else high_expr


def produce(n,batch=256):
    folder=Path('slim')
    orbits=list(cycles(n))
    names=[]
    values=[]
    modules=[]
    for start in range(0,len(orbits),batch):
        group=orbits[start:start+batch]
        identifier=f'Pack{n}Part{start//batch}'
        modules.append(identifier)
        variable=identifier+'Rows'
        constant=identifier+'Value'
        names.append(variable)
        values.append(constant)
        line=['module', 'public import CoverSeed', '@[expose] public section',
              'set_option maxRecDepth 100000','set_option maxHeartbeats 0','namespace OMA.DeBruijnCert']
        rows=[f'rotationRow {n} {len(row)} {2*row[0]+bin(row[0]).count("1")%2}' for row in group]
        mask=0
        for row in group:
            for x in row: mask |= 1<<x
        cap=sum(1 if len(row)==1 else len(row)//2 for row in group)
        line.append(f'noncomputable def {variable} : List (List ℕ) := ['+', '.join(rows)+']')
        line.append(f'def {constant} : CoverSummary := ⟨{mask_expression(mask,2**n//512)},true,{cap}⟩')
        line.append(f'theorem {identifier}Ok : summary {n} {variable} = {constant} := by rfl')
        line.append('end OMA.DeBruijnCert')
        (folder/(identifier+'.lean')).write_text('\n\n'.join(line)+'\n')
    final=['module', *['public import '+m for m in modules], '@[expose] public section',
           'set_option maxRecDepth 100000', 'set_option maxHeartbeats 0','namespace OMA.DeBruijnCert']
    def chunks(xs):
        if len(xs)==1:return xs[0]
        half=len(xs)//2
        return f'({chunks(xs[:half])} ++ {chunks(xs[half:])})'
    size=sum(1 if len(row)==1 else len(row)//2 for row in orbits)
    final.append(f'noncomputable def allPack{n} := {chunks(names)}')
    final.append(f'theorem upper{n} : OMA.S_oeis_a006946.indepNum {n} ≤ {size} := by')
    final.append(f'  apply upper_summary {n} allPack{n} {size}')
    final.append(f'  simp only [allPack{n}, summary_append, '+', '.join(x+'Ok' for x in modules)+']')
    final.append('  rfl')
    final.extend([f'#print axioms upper{n}','end OMA.DeBruijnCert'])
    (folder/(f'UpperSplit{n}.lean')).write_text('\n'.join(final)+'\n')
    print(len(modules),'groups;',size,'upper bound')


def improve_upper():
    import subprocess
    import sys
    subprocess.run([sys.executable, str(Path(__file__).resolve().parent/'merge_coverage.py')], check=True)

def improve_lower():
    n=18
    folder=Path('slim')
    out=['module','public import Join']+['public import Witness18Block'+str(k) for k in range(128)]
    out+=['public section','namespace OMA.DeBruijnCert']
    counts={}
    for k in range(128):
        s=(folder/f'Witness18Block{k}.lean').read_text()
        d,i,v=map(int,re.search(r'theorem cnt18_(\d+)_(\d+) : tally .*? = (\d+) :=',s).groups())
        counts[d,i]=v
    for d in range(12,19):
        for i in range(0,2**n,2**d):
            j=i+2**(d-1)
            a=counts[d-1,i]
            b=counts[d-1,j]
            c=a+b
            counts[d,i]=c
            f='(checked 18 selected18)'
            out+=[f'private theorem cnt18_{d}_{i} : tally {f} {d} {i} = {c} :=',
                  f'  tally_join {f} {d-1} {i} {j} {a} {b} {c} cnt18_{d-1}_{i} cnt18_{d-1}_{j} rfl rfl']
    out+=['theorem lower18 : 124174 ≤ OMA.S_oeis_a006946.indepNum 18 :=',
          '  certified_count 18 selected18 124174 cnt18_18_0','#print axioms lower18','end OMA.DeBruijnCert']
    (folder/'LowerSplit18.lean').write_text('\n'.join(out)+'\n')


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('upstream',type=Path,help='open-math-agents checkout')
    cli.add_argument('build',type=Path,help='fresh directory for generated Lean sources and outputs')
    args=cli.parse_args()
    src=Path(__file__).resolve().parent
    orig=(args.upstream/'statements/oeis-a006946.lean').read_text()
    graph=orig[orig.index('namespace OMA.'):orig.index('/-- Number of binary necklaces')].strip()
    expected='8c3e619be0ea9169373fd320745eb027039f0cd6568ee496f78e76545286cc77'
    if hashlib.sha256(graph.encode()).hexdigest()!=expected:
        raise SystemExit('upstream graph declarations changed; inspect them before replay')
    args.build.mkdir(parents=True,exist_ok=False)
    os.chdir(args.build)
    dest=Path('slim')
    (dest/'OMAStatements').mkdir(parents=True)
    (dest/'OMAStatements/S_oeis_a006946.lean').write_text(
        'module\n\npublic import Mathlib.Data.Finset.Card\npublic import Mathlib.Order.Lattice.Nat\n'
        '\n@[expose] public section\n\n'+graph+'\n\n\nend OMA.S_oeis_a006946\n')
    for f in ('Cert.lean','Upper.lean','Summary.lean','CoverSeed.lean','Join.lean','Exact18.lean'):
        shutil.copyfile(src/f,dest/f)
    witness=(src.parents[1]/'certificates/binary-18.bits').read_bytes()
    if hashlib.sha256(witness).hexdigest()!='daf6f43a578ca17ec66711ef8ed1947dc3c6a1dfac0cc7c8cae40fe48f1ac5df':
        raise SystemExit('the order-18 witness does not match the checked certificate')
    mask=int.from_bytes(witness,'little')
    generate(18,mask)
    split(18)
    improve_lower()
    produce(18,batch=96)
    improve_upper()
    units=['OMAStatements/S_oeis_a006946','Cert','Upper','Summary','CoverSeed','Join','WitnessData18']
    units += [f'Witness18Block{i}' for i in range(128)]+['LowerSplit18']
    units += [f'Pack18Part{i}' for i in range(144)]+['UpperSplit18','Exact18']
    (dest/'units.txt').write_text('\n'.join(units)+'\n')

if __name__=='__main__':
    main()
