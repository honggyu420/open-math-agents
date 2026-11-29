"""Audit equal-rotation deletion constraints and all seven-point fractional chambers."""
import argparse
import gzip
from fractions import Fraction
from itertools import product
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from check_prime_selector_five_table import classify, pure_winners


def write_five_table(path):
    table = bytearray()
    for bins in product(range(15), repeat=4):
        points = (0, *sorted(5*b+i+1 for i,b in enumerate(bins)))
        a, = pure_winners(75, points)
        table.append(a)
    path.write_bytes(table)


def audit_progressions():
    # The circular order and the 15-grid order after any re-rooting are constant
    # between successive values at which 15(i-j)*step is an integer.
    walls = sorted({Fraction(k,15*s) for s in range(1,7) for k in range(15*s+1)})
    minimum = 1
    weighted = {}
    for lo,hi in zip(walls,walls[1:]):
        step = (lo+hi)/2
        m = step.denominator
        t = step.numerator
        ordered = sorted(range(7),key=lambda i:(i*t)%m)
        if not any(all(((i*parity - (i*t)//m) % 2) == j%2 for j,i in enumerate(ordered))
                   for parity in range(2)):
            continue
        points = [(i*t)%m for i in ordered]
        doubled = points + [m+x for x in points]
        lower = [classify(m,tuple(doubled[j+1:j+6])) for j in range(7)]
        movable = [lower[j]==0 and lower[(j+1)%7]%2==0 for j in range(7)]
        left,right = sorted((ordered.index(0),ordered.index(6)))
        assert movable[left] == movable[right]
        indices = [j for j in range(7) if j!=right and movable[j]]
        successes = 0
        total = 2**len(indices)
        for bits in product(range(2),repeat=len(indices)):
            choices = dict(zip(indices,bits))
            choices[right] = choices.get(left,0)
            forecasts = [((1+lower[j])%2)^choices.get(j,0) for j in range(7)]
            winners = [a for a in range(7) if all(a==j or (a-j)%7%2==f for j,f in enumerate(forecasts))]
            assert len(winners)<=1
            successes += len(winners)
        prob = Fraction(successes,total)
        weighted[prob] = weighted.get(prob,0)+1
        minimum = min(minimum,prob)
    print(f"admissible progression intervals {sum(weighted.values())}, minimum probability {minimum}")
    print({str(k):v for k,v in sorted(weighted.items())})
    assert minimum > 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all",action="store_true",help="also audit all 15^6 seven-point chambers")
    args = parser.parse_args()
    audit_progressions()
    if args.all:
        with TemporaryDirectory() as temp:
            folder = Path(temp)
            lookup = folder/"five-table"
            write_five_table(lookup)
            source = Path(__file__).with_name("check_seven_chambers.cpp")
            binary = folder/"seven"
            subprocess.run(["c++","-O3","-std=c++17",str(source),"-o",str(binary)],check=True)
            subprocess.run([str(binary),str(lookup)],check=True)
            propagate=folder/"propagate"
            domains=folder/"domains"
            source=Path(__file__).with_name("check_seven_propagation.cpp")
            subprocess.run(["c++","-O3","-std=c++17",str(source),"-o",str(propagate)],check=True)
            subprocess.run([str(propagate),str(lookup),str(domains)],check=True)
            subprocess.run([str(binary),str(lookup),str(domains)],check=True)
            repair=folder/"universal-repair"
            encoded=Path(__file__).with_name("universal-seven-switches.bin.gz").read_bytes()
            repair.write_bytes(gzip.decompress(encoded))
            subprocess.run([str(binary),str(lookup),"--repair",str(repair)],check=True)
