"""Find and independently replay a common odd-run matching and sharp simple set."""
import argparse
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import subprocess

from check_necklace_holes import partitions, solve
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from even_search import generate


def search(n, solver):
    parts, _ = partitions(n)
    with TemporaryDirectory() as directory:
        cnf, model = (Path(directory)/name for name in ("search.cnf", "model.txt"))
        generate(n, cnf)
        lines = cnf.read_text().splitlines()
        nvar = int(lines[0].split()[2])
        options = {}
        for w in range(1, 2**n-1):
            bits = format(w, f"0{n}b")
            if (n-len(bits.lstrip("1"))) % 2 and (n-len(bits.rstrip("0"))) % 2:
                nvar += 1
                options[w] = nvar
                lines.append(f"-{nvar} -{w+1} 0")
        for partition in parts:
            for cycle in partition:
                if len(cycle) == 1:
                    continue
                available = [options[w] for w in cycle if w in options]
                assert available
                lines.append(" ".join(map(str, available))+" 0")
                for i,a in enumerate(available):
                    for b in available[i+1:]:
                        lines.append(f"-{a} -{b} 0")
        lines[0] = f"p cnf {nvar} {len(lines)-1}"
        cnf.write_text("\n".join(lines)+"\n")
        result = subprocess.run([solver, "-q", "--sat", "-w", str(model), str(cnf)])
        if result.returncode != 10:
            raise RuntimeError(f"solver exited {result.returncode}")
        parsed = {int(lit) for line in model.read_text().splitlines() if line.startswith("v ") for lit in line.split()[1:] if int(lit)>0}
        holes = {w for w,var in options.items() if var in parsed}
        sharp, components = solve(n, parts, holes, simple=True)
        assert sharp is not None
        print(f"n={n}, verified {len(holes)} common holes, {components} path/cycle components, {len(sharp)} selected")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="+")
    parser.add_argument("--solver", default="cadical")
    args=parser.parse_args()
    for n in args.orders:
        search(n,args.solver)
