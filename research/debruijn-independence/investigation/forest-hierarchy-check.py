"""Exhaust the adaptive hierarchy certificates without an optimization solver."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location('cluster', Path(__file__).with_name('forest-cluster-check.py'))
cluster = module_from_spec(spec)
spec.loader.exec_module(cluster)


def can_flip(text):
    opened = []
    for i, bit in enumerate(text):
        if bit == '1':
            opened.append(i)
        elif opened:
            opened.pop()
    gaps = [b-a-1 for a,b in zip(opened, opened[1:]+[len(text)])]
    return any(gaps[::2])


def options(text):
    val, plus = cluster.profile(int(text,2),len(text))
    rev = cluster.reverse_complement(int(text,2),len(text))
    _, minus = cluster.profile(rev,len(text))
    if plus or minus or can_flip(text) or can_flip(format(rev,f'0{len(text)}b')):
        return {0,1}
    return {val}


def patterns(word):
    m = len(word)
    contexts = [(word*2)[i:i+m-2] for i in range(m)]
    local = [options(u) for u in contexts]
    result = []
    for equal_edge in range(m):
        for start in range(2):
            assignment = {}
            for step in range(m):
                i = (equal_edge+1+step) % m
                u = contexts[i]
                bit = start ^ (step % 2)
                if bit not in local[i] or assignment.get(u,bit) != bit:
                    break
                assignment[u] = bit
            else:
                result.append(assignment)
    return result


def compatible(layers, fixed):
    if not layers:
        return True
    for p in layers[0]:
        if all(fixed.get(u,b)==b for u,b in p.items()):
            next_fixed = fixed.copy()
            next_fixed.update(p)
            if compatible(layers[1:],next_fixed):
                return True
    return False


def verify(words, expected):
    choices = [patterns(w) for w in words]
    assert [len(p) for p in choices] == expected
    assert not compatible(choices,{})
    assert all(compatible(choices[:i]+choices[i+1:],{}) for i in range(len(choices)))
    print(f'order {len(words[0])-1}: {expected}, joint conflict, every single omission feasible')


if __name__ == '__main__':
    verify(['0000101011011','0000101101011','0011101011011','0011101101011',
            '0101101011011'], [4,2,11,10,10])
    verify(['00001011011','00010110101','01010111011','01011011011'], [2,2,8,6])
