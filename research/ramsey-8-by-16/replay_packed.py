"""Independent replay of the fixed-width BTree/signed-bitmask token format."""
import json
import sys
from pathlib import Path

def replay(cnf,manifest,proof):
    settings=json.loads(manifest.read_text())
    cert=json.loads(proof.read_text())
    masks=[int(cert[key],16) for key in ('rMask','sMask')]
    words=[]
    index=0
    for line in cnf.read_text().splitlines():
        if not line or line[0] in 'pc':continue
        lits=list(map(int,line.split()))
        assert lits[-1]==0 and 0 not in lits[:-1]
        group=int(index>=settings['nRamsey'])
        j=index-(settings['nRamsey'] if group else 0)
        if (masks[group]>>j)&1:
            words.append((sum(1<<(i-1) for i in set(lits) if i>0),
                          sum(1<<(-i-1) for i in set(lits) if i<0)))
        index+=1
    table=[words[0]]*(1<<cert['depth'])
    table[:len(words)]=words
    width=cert['tokBits']
    field=(1<<width)-1
    def unpack():
        for chunk in cert['chunks']:
            v=int(chunk,16)
            for j in range(cert['perChunk']):
                yield v&field
                v>>=width
            assert not v
    tokens=iter(unpack())
    for step in range(1,cert['steps']+1):
        dest=next(tokens)-1
        head=next(tokens)-1
        assert 0<=dest<len(table) and 0<=head<len(table)
        pos,neg=table[head]
        for _ in range(cert['chainFuel']):
            token=next(tokens)
            if not token:break
            plus,minus=table[token-1]
            cross1=pos&minus;cross2=neg&plus
            assert bool(cross1)!=bool(cross2)
            pivot=cross1|cross2
            assert pivot & (pivot-1)==0
            pos=(pos|plus)^pivot
            neg=(neg|minus)^pivot
        else: raise ValueError('chain fuel exhausted')
        if (pos,neg)==(0,0):
            assert step==cert['steps']
            return step
        table[dest]=(pos,neg)
    raise ValueError('no empty resolvent')
if __name__=='__main__':
    print('Verified empty clause at step',replay(*(Path(p) for p in sys.argv[1:])))
