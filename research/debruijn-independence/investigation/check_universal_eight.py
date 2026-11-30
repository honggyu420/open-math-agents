"""Exact proof replay for the complete eight-descent layer."""
import argparse
import gzip
import json
from itertools import combinations
from pathlib import Path
from random import Random
import re
import subprocess
from tempfile import TemporaryDirectory

from check_contextual_seven import BASES, audit_six, audit_seven, normalized_grid
from check_seven_switches import write_five_table
from universal_eight import make_selector


def contextual_geometries():
    seen=set()
    for base in BASES:
        for u in range(75):
            raw=tuple(sorted([2*x for x in base]+[2*u+1]))
            i1=raw.index(2*u+1)
            six=normalized_grid(150,raw,6)
            for v in range(six[i1],90):
                raw7=tuple(sorted([2*x for x in six]+[2*v+1]))
                i2=raw7.index(2*v+1)
                seven=normalized_grid(180,raw7,7)
                for w in range(seven[i2],105):
                    raw8=tuple(sorted([2*x for x in seven]+[2*w+1]))
                    i3=raw8.index(2*w+1)
                    eight=normalized_grid(210,raw8,8)
                    # Ordered insertions leave all previous indices intact.
                    for e in range(8):
                        original=iter((0,0,1,0,0))
                        parity=tuple((e>>(2 if i==i3 else 1 if i==i2 else 0))&1
                                     if i in (i1,i2,i3) else next(original) for i in range(8))
                        odd=sum(a!=b for a,b in zip(parity,parity[1:]))+(parity[-1]==parity[0])
                        if odd not in (5,7): continue
                        root=0
                        if odd==7:
                            root=next(i for i in range(8) if parity[i]==(parity[(i+1)%8]^(i==7)))
                        points=tuple((eight[(root+j)%8]-eight[root])%120 for j in range(8))
                        bits=sum((parity[(root+j)%8]^parity[root]^(root+j>=8))<<j for j in range(8))
                        row=bytes((*points,bits))
                        if row not in seen:
                            seen.add(row)
                            yield row,odd


def old_exceptions():
    groups=[(17836,range(52,57),(57,)),(254086,range(53,57),(57,58))]
    groups.extend((key,range(53,58),(58,)) for key in (266686,267526,267540,267541))
    result=set()
    for key,early,late in groups:
        anchors=[0]
        for i in range(1,6):
            anchors.append(2*(6*(key%15)+i))
            key//=15
        anchors.sort()
        for p in early:
            for q in late:
                assert p<q and p%6!=q%6
                raw=(8*p+2,8*q+6,*(4*x+720 for x in anchors))
                grid=normalized_grid(720,tuple(x-raw[0] for x in raw),8)
                result.add(bytes((*grid,84)))
    assert len(result)==33
    return result


def physical_test(choose,m,s):
    a=choose(m,s)
    assert a in s,(m,s,a)
    for j in s:
        if j==a: continue
        b=choose(m,tuple(x for x in s if x!=j))
        assert (a-j)%m%2==(b-j)%m%2
    rot=tuple(sorted((x+1)%m for x in s))
    assert choose(m,rot)==(a+1)%m


def small_physical(choose,m):
    count=0
    for bars in combinations(range(m-9),7):
        gaps=tuple(2+b-a-1 for a,b in zip((-1,)+bars,bars+(m-9,)))
        if any(gaps[i:]+gaps[:i]<gaps for i in range(1,8)): continue
        points=[0]
        for gap in gaps[:-1]: points.append(points[-1]+gap)
        physical_test(choose,m,tuple(points))
        count+=1
    return count


def build(work,root,stem):
    binary=work/stem
    subprocess.run(["c++","-O3","-std=c++17",str(root/(stem+".cpp")),"-o",str(binary)],check=True)
    return str(binary)


if __name__=="__main__":
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--small",type=int,nargs="*",default=[23,29],help="actual circumferences for direct replay")
    options=args.parse_args()
    root=Path(__file__).resolve().parent
    audit_six()
    audit_seven()
    with TemporaryDirectory() as directory:
        work=Path(directory)
        five,endpoint,cutoff,ties,bad,inside=(work/n for n in ("five","endpoints","cutoff","ties","bad","inside"))
        write_five_table(five)
        endpoint.write_bytes(gzip.decompress((root/"eight-density-switches.bin.gz").read_bytes()))
        ties.write_bytes(gzip.decompress((root/"universal-eight-seven-ties.bin.gz").read_bytes()))
        table=bytearray([16,0]*450)
        for (a,b,cmp),(cut,fract) in json.loads((root/"prime-selector-five-table.json").read_text()):
            i=2*((15*a+b)*2+cmp)
            table[i:i+2]=bytes((cut,fract))
        cutoff.write_bytes(table)
        run7=build(work,root,"check_seven_chambers")
        subprocess.run([run7,str(five),"--repair",str(endpoint)],check=True)
        volume=build(work,root,"check_eight_density")
        result=subprocess.run([volume,str(five),str(endpoint)],check=True,text=True,capture_output=True).stdout
        print(result,flush=True,end="")
        found=re.search(r"rejected eight-point chambers (\d+) / (\d+)",result)
        assert found and tuple(map(int,found.groups()))==(33*7**7,105**7)
        old=old_exceptions()
        bad.write_bytes(b"".join(sorted(old)))
        counts={5:0,7:0}
        observed=set()
        rng=Random(8917)
        choose=make_selector(root)
        direct=0
        with inside.open("wb") as out:
            for index,(row,odd) in enumerate(contextual_geometries()):
                out.write(row)
                counts[odd]+=1
                if row in old: observed.add(row)
                if index%997==0 or row in old:
                    m=1000003
                    rank_sample=(0,*sorted(rng.sample(range(1,99),7)))
                    coordinates=[100*(v//8)+rank_sample[v%8] for v in row[:8]]
                    parity=[(row[8]>>i)&1 for i in range(8)]
                    points=tuple(2*((x*m-e*1500+1500)//3000)+e for x,e in zip(coordinates,parity))
                    physical_test(choose,m,points)
                    direct+=1
        assert counts=={5:838222,7:72469} and observed==old
        print(f"contextual chambers {counts}, direct physical samples {direct}",flush=True)
        verify=build(work,root,"check_universal_eight")
        common=[verify,str(five),str(endpoint),str(cutoff),str(ties)]
        subprocess.run(common+[str(bad),"old"],check=True)
        subprocess.run(common+[str(inside),"context"],check=True)
        for m in options.small:
            print(f"m={m}: all {small_physical(choose,m)} eight-mark necklaces passed physical checks",flush=True)
