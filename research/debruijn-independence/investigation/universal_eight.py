"""Reference evaluator for the contextual eight-layer construction."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import gzip, struct

from check_contextual_seven import contextual_low, children, candidates, chamber
from check_prime_selector_five_table import choose_mask, classify
from check_prime_selector_five_runs import blocks


def table_id(m, order):
    result=0
    for b in chamber(m,order): result=15*result+b
    return result


def tables(directory):
    endpoint=gzip.decompress((directory/"eight-density-switches.bin.gz").read_bytes())
    raw=gzip.decompress((directory/"universal-eight-seven-ties.bin.gz").read_bytes())
    return endpoint,{v for v, in struct.iter_unpack("<Q",raw)}


def make_selector(directory=None, table_data=None):
    """Return a rotation-equivariant selector for sorted nonempty descent masks.

    Its domain is every mask of at most eight marks and every mask with at
    most three odd gaps, at odd circumference coprime to 105.
    """
    if directory is None: directory=Path(__file__).resolve().parent
    table,geometries=tables(directory) if table_data is None else table_data
    def old_scan(m,marks):
        runs=blocks(m,marks)
        reps=tuple(r[-1]%m for r in runs)
        unwrapped=tuple(r[-1] for r in runs)
        w=classify(m,unwrapped);right=reps[w]
        for x in runs[w][:-1]:
            earlier=x%m
            arr=tuple(sorted((v-right)%m for v in reps+(earlier,)))
            repl=arr[1:]
            if repl[classify(m,repl)]%2==0: continue
            best=max(range(6),key=lambda i:7*arr[i]-i*m)
            pos=table_id(m,(earlier,*reps))
            if (table[pos//4]>>(2*(pos%4)+best%2))&1: return earlier
        return right

    @lru_cache(maxsize=300000)
    def get(m,s):
        if len(s)<=5 or len(blocks(m,s))<=3: return contextual_low(m,s)
        if len(s)>8: raise ValueError("at most eight marks")
        if len(s)==6:
            options=candidates(m,s,[get(m,f) for f in children(s)])
            if len(options)==1:return options[0]
            original=old_scan(m,s)
            assert original in options
            return original
        if len(s)==7 and len(blocks(m,s))==5 and all(
                contextual_low(m,q)==choose_mask(m,q) for q in combinations(s,5)):
            return old_scan(m,s)
        low=[get(m,f) for f in children(s)]
        options=candidates(m,s,low)
        if len(options)==1: return options[0]
        if not options: return None
        a,b=options
        if (b-a)%m%2: a,b=b,a
        if len(s)==8:return a
        i=s.index(a);ordered=s[i:]+s[:i]
        key=table_id(m,ordered)
        for left,right in zip(ordered,ordered[1:]+ordered[:1]):
            key=2*key+(right-left)%m%2
        for j in ordered: key=2*key+(low[s.index(j)]-j)%m%2
        return b if key in geometries else a
    return get
