"""Rebuild the finite eight-descent verifications, using both universal lower tables."""
import argparse
import gzip
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from math import comb
from check_seven_switches import write_five_table

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("circumferences",type=int,nargs="+")
    args=parser.parse_args()
    source=Path(__file__).with_name("check_eight_concrete.cpp")
    with TemporaryDirectory() as directory:
        work=Path(directory)
        five=work/"five"
        seven=work/"seven"
        binary=work/"check"
        write_five_table(five)
        seven.write_bytes(gzip.decompress(source.with_name("universal-seven-switches.bin.gz").read_bytes()))
        subprocess.run(["c++","-O3","-std=c++17",str(source),"-o",str(binary)],check=True)
        subprocess.run([str(binary),str(five),str(seven),*map(str,args.circumferences)],check=True)
        for m in args.circumferences:
            h=(m-1)//2
            vertices=sum(comb(m,2*j+1) for j in range(9))
            maximum,remainder=divmod(h*sum(comb(m,2*j) for j in range(1,9))+9*comb(m,18),m)
            assert remainder==0
            print(f"order {m-1}: {vertices} vertices, simple maximum {maximum+1}, looped {maximum}")
