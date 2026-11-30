"""Replay the 105^7 volume and cross-check sample fibers via physical word masks."""
import argparse
import gzip
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from check_seven_switches import write_five_table
import seven_selector
from seven_selector import choose


def direct_sample(fixed, expected):
    m=1000003
    total=missed=0
    # The fixed six marks are on the 105 grid with fractional ranks 0 through 5.
    # Insert p, renormalize those seven marks, then insert q in its final gap.
    # This enumerates the joint eight chambers independently of the volume formula.
    for pslot in range(fixed[-1],630):
        seven=tuple(2*x for x in fixed)+(2*pslot+1,)
        scaled=[divmod(105*x,1260) for x in seven]
        fractions=sorted(f for _,f in scaled)
        normalized=tuple(7*b+fractions.index(f) for b,f in scaled)
        for qslot in range(normalized[-1],735):
            surrogate=tuple(2*x for x in normalized)+(2*qslot+1,)
            parity=(0,1,0,1,0,1,0,0)
            points=tuple(2*((x*m-e*1470+1470)//2940)+e for x,e in zip(surrogate,parity))
            check=[divmod(105*x,m) for x in points]
            original=[divmod(105*x,1470) for x in surrogate]
            assert [b for b,f in check]==[b for b,f in original]
            assert sorted(range(8),key=lambda j:check[j][1])==sorted(range(8),key=lambda j:original[j][1])
            lower=[choose(m,points[:i]+points[i+1:]) for i in range(8)]
            if not any(all(a==j or (a-j)%m%2==(b-j)%m%2 for j,b in zip(points,lower)) for a in points):
                missed+=1
            total+=1
    assert missed==expected,(fixed,missed,expected)
    print(f"fixed six-point fiber {fixed}: {missed}/{total} failed by direct physical deletions",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--improved",action="store_true",help="also audit the second universal endpoint certificate")
    args=parser.parse_args()
    source=Path(__file__).with_name("check_eight_density.cpp")
    with TemporaryDirectory() as directory:
        work=Path(directory)
        five,seven,binary,samples=(work/n for n in ("five","seven","check","samples"))
        write_five_table(five)
        subprocess.run(["c++","-O3","-std=c++17",str(source),"-o",str(binary)],check=True)
        tables=["universal-seven-switches.bin.gz"]
        if args.improved: tables.append("eight-density-switches.bin.gz")
        for name in tables:
            print(name,flush=True)
            contents=gzip.decompress(source.with_name(name).read_bytes())
            seven.write_bytes(contents)
            seven_selector.repair_table=lambda:contents
            choose.cache_clear()
            if name=="eight-density-switches.bin.gz":
                seven_check=work/"seven-check"
                seven_source=source.with_name("check_seven_chambers.cpp")
                subprocess.run(["c++","-O3","-std=c++17",str(seven_source),"-o",str(seven_check)],check=True)
                subprocess.run([str(seven_check),str(five),"--repair",str(seven)],check=True)
            subprocess.run([str(binary),str(five),str(seven),str(samples)],check=True)
            for row in samples.read_text().splitlines():
                *fixed,expected=map(int,row.split())
                direct_sample(tuple(fixed),expected)
            assert len(samples.read_text().splitlines())==4
