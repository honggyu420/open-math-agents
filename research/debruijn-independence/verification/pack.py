"""Turn the compact solver's model and word-state map into a packed certificate."""
from array import array
from pathlib import Path
import sys

def write(n, state_path, solution_path, path, extra=None):
    states = Path(state_path).read_bytes()
    assert len(states) == 1 << n
    model = bytearray(1 + states.count(0))
    with Path(solution_path).open() as stream:
        assert stream.readline().strip() == 's SATISFIABLE'
        for line in stream:
            pieces=line.split()
            if len(pieces)>0 and pieces[0]=='v':
                for piece in pieces[1:]:
                    x=int(piece)
                    if x>0:model[x]=1
    equivalence=None
    if extra:
        equivalence=array('i')
        with Path(extra).open('rb') as f: equivalence.fromfile(f, len(model)-1)
    bits=bytearray((1<<n)//8); v=0
    for i,x in enumerate(states):
        if x==0:
            if equivalence:
                lit=equivalence[v]; picked=model[abs(lit)] ^ (lit<0)
            else:picked=model[v+1]
            v+=1
        else: picked = x==1
        if picked:bits[i//8]|=1<<(i%8)
    Path(path).write_bytes(bits)
if __name__=='__main__':
    write(int(sys.argv[1]),*sys.argv[2:])
